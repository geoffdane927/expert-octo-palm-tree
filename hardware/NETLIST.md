# Electrical connection plan — TLC555 revision

This document is a pin-level reference for the core oscillator and major IC interfaces. It is not a KiCad-generated netlist; the effects circuits and board connectivity still need to be captured in the native schematic.

## U1 — TLC555CP VCO (PDIP-8)

| Pin | Name | Connection |
|---:|---|---|
| 1 | GND | AGND |
| 2 | TRIG | KEY_TIMING |
| 3 | OUT | VCO_SQUARE |
| 4 | RESET | +5V_A |
| 5 | CTRL | 10nF C0G to AGND |
| 6 | THRES | KEY_TIMING (tie to pin 2) |
| 7 | DISCH | KEY_DISCH |
| 8 | VDD | +5V_A |

- C_TIMING = 10nF C0G from KEY_TIMING to AGND.
- R_A = 10.0kΩ 0.1% from +5V_A to KEY_DISCH.
- The wired stylus probe connects to KEY_TIMING.
- Each of the 20 key pads connects to KEY_DISCH through its two-resistor series/parallel network in hardware/keyboard_values.csv.
- U1 decoupling: 100nF ceramic plus 1uF local bulk from pin 8 to pin 1.
- Formula: f ≈ 1.44 / ((R_A + 2R_B) × C_TIMING).

## Power

- BT1 two AA cells in series -> SW1 -> U7 VIN.
- U7 GND -> AGND; U7 5V -> +5V_A; U7 EN must be wired according to the exact module revision and desired switch behaviour.
- Module pads are labelled VIN, GND, 5V, EN. The module's output is approximately 5.2V.
- U1 TLC555, U2/U3 MCP6004, U4 V3102D, U5 V3207D and U6 LM386N-1 use +5V_A.
- Each IC has local 100nF bypassing. Add 10uF near BBD and 100uF near power entry.
- VREF_RAW: 47k from +5V_A to node and 47k from node to AGND; 47uF + 100nF from node to AGND. U2A buffers VREF_RAW to VREF.
- VREF is an audio bias node, not ground. Keep AGND return currents separate from boost switch current loops.

## U2 — MCP6004 audio/VREF

Use one channel as a unity VREF buffer. Use a second channel as the VCO audio buffer/drive preamp. Tie unused op-amp inputs to a defined valid bias (VREF) and configure the outputs so no input floats. Confirm package pin numbering from the exact Microchip datasheet when generating the KiCad symbol.

## U3 — MCP6004 phaser

Four first-order all-pass stages, one op-amp per stage. Each stage follows the standard equal-resistor all-pass topology. Starting values: two equal 39kΩ resistors in the inverting path, 39kΩ/10nF RC network on the non-inverting path. Bias the circuit around VREF. P3 is the wet/dry control.

## U4 — Coolaudio V3102D clock driver (DIP-8)

| Pin | Name | Connection |
|---:|---|---|
| 1 | VDD | +5V_A |
| 2 | CP1 | U5 V3207D pin 2 (CP4) |
| 3 | VSS | AGND |
| 4 | CP2 | U5 V3207D pin 6 (CP2) |
| 5 | RCext3 | Reference timing capacitor node |
| 6 | RCext2 | Reference timing resistor node |
| 7 | RCext1 | Reference timing resistor/capacitor node |
| 8 | VGG | U5 V3207D pin 4 (VGG) |

Use the exact Coolaudio reference timing network, starting from 180kΩ and 68pF. P1 may vary the timing resistance only after verifying the complete clock range with an oscilloscope.

## U5 — Coolaudio V3207D BBD (DIP-8)

| Pin | Name | Connection |
|---:|---|---|
| 1 | GND | AGND |
| 2 | CP4 | U4 V3102D pin 2 |
| 3 | IN | Filtered, VREF-biased audio input |
| 4 | VGG | U4 V3102D pin 8 |
| 5 | VDD | +5V_A |
| 6 | CP2 | U4 V3102D pin 4 |
| 7 | OUT1 | Manufacturer output/filter network |
| 8 | OUT2 | Manufacturer output/filter network |

Reproduce the V3207 datasheet's SG bias, input network, output mixing, decoupling and coupling capacitors. Include input anti-alias/pre-emphasis and output reconstruction/de-emphasis. Never wire BBD pins directly to the headphone amplifier. The clock must remain within the V3207's 10–200kHz specified range.

## U6 — LM386N-1 headphone amplifier (DIP-8)

- Pin 6 -> +5V_A; pin 4 -> AGND.
- Pin 2 -> AGND or the exact datasheet input bias arrangement.
- Pin 3 <- MASTER wiper through the input coupling capacitor.
- Pin 5 -> output coupling capacitor -> headphone isolation network.
- Pins 1 and 8 open for gain 20 initially; pin 7 bypass per TI datasheet.
- TRS tip and ring receive mono through separate isolation resistors; sleeve -> AGND.
- Select output capacitor and resistors for 32Ω/64Ω loads, then test DC offset, clipping, oscillation and turn-on/off transients on dummy loads.

## Missing before netlist/PCB release

The full BBD filter values, LFO/chorus clock modulation, swept-phaser control, exact LM386 network, complete op-amp pin allocation, all passives and footprints still need a native KiCad schematic. Do not use this connection plan as a manufacturing netlist.

## MCP6004-I/P pin map (both U2 and U3, DIP-14)

| Pin | Function |
|---:|---|
| 1 | OUT A |
| 2 | IN A− |
| 3 | IN A+ |
| 4 | VDD (+5V_A) |
| 5 | IN B+ |
| 6 | IN B− |
| 7 | OUT B |
| 8 | OUT C |
| 9 | IN C− |
| 10 | IN C+ |
| 11 | VSS (AGND) |
| 12 | IN D+ |
| 13 | IN D− |
| 14 | OUT D |

For U2, channel A buffers VREF (pins 3/2/1); channel B is the VCO preamp/drive (5/6/7); channel C is available for dry/wet summing (10/9/8); channel D is reserved for output buffering or an additional active filter (12/13/14). For U3, channels A–D implement the four all-pass sections. Bypass pin 4 to pin 11 locally with 100nF plus the local bulk capacitor. Any unused channel must have its inputs tied to a valid bias and its output configured so it cannot oscillate.
