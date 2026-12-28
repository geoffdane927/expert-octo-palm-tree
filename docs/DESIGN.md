# Pocket Analog Synth — revised 2×AA design brief

## Product target
- Monophonic stylus-played analogue synthesizer.
- Twenty chromatic copper pads, A3 through E5.
- Approximate enclosure target: 155 × 96 × 35 mm.
- Two replaceable AA cells, alkaline or NiMH.
- 3.5mm TRS headphone output; mono duplicated to left and right.
- Five controls: DELAY, CHORUS, PHASER, DRIVE and MASTER.
- Through-hole parts and hand-solderable connectors wherever practical.

## Architecture correction

The original CD40106/2.2RC keyboard calculations were only a concept and have been superseded. The new oscillator direction is a **TLC555CP CMOS timer** in astable mode. A 10nF C0G timing capacitor and 10.0k fixed R_A1 are used. The stylus lead connects to the joined TRIG/THRES timing node; each exposed key pad connects to DISCH through its own calculated R_B network. Touching a key inserts that resistance into the oscillator timing path.

The hardware/keyboard_values.csv file gives two-resistor E96 series/parallel combinations for each note. The ideal 555 model is:

\[
f \approx \frac{1.44}{(R_A1+2R_B)C}
\]

The nominal resistor combinations are within 0.2 cents of equal-tempered targets in this simplified equation. That is a mathematical selection result, **not** a measured tuning guarantee. Use 0.1% metal-film resistors and a stable C0G timing capacitor; tune the assembled circuit using a frequency counter/audio analyser. The TLC555 threshold ratio, timing-capacitor tolerance, parasitics, stylus contact and temperature all affect the actual result.

## Power

Two AA cells in series provide nominal 3.0V alkaline or 2.4V NiMH. The selected Adafruit MiniBoost TPS61023 module accepts this input range and produces approximately 5.2V. The module's output-current capability falls as input voltage falls; the module vendor reports approximately 500mA maximum at 2.5V input and 800mA at 3.0V input under its test conditions. These figures do not guarantee what a particular AA cell pair can sustain.

Use a main battery switch, local 100nF decoupling at each IC, bulk capacitance near the power entry and BBD, and a quiet analogue return strategy. Reverse-polarity protection, battery low-voltage behaviour and boost ripple must be verified before release. Keep the converter and its switching-current loop away from the timing capacitor, stylus input, BBD input and headphone path.

## Audio and effects

The audio path is: TLC555 square-wave output → AC coupling and VREF bias → DRIVE gain/clipper → PHASER all-pass network → BBD delay/chorus core → wet/dry mix → LM386N-1 headphone stage.

- MCP6004-I/P is selected for low-voltage analogue processing. Its 1MHz GBW and 0.6V/µs slew rate impose limits; check every stage's gain and bandwidth.
- Four first-order all-pass stages can form the phaser. The documented starting network uses 39kΩ and 10nF per section, with a fixed nominal corner near 408Hz. P3 adjusts wet/dry mix. This is a fixed phase network, not an LFO-swept phaser.
- A swept phaser requires a low-frequency oscillator and four matched voltage-controlled resistances; this is not yet finalized.
- Coolaudio V3102D and V3207D form the BBD delay core. Use the exact manufacturer reference circuit, input/output filters and bias networks. The V3207 provides 2.56–51.2ms delay, suitable for chorus/flanging and short slap, not long echo.
- Chorus requires bounded modulation of the BBD clock. The LFO/JFET control is not yet fully designed or validated.
- LM386N-1 is used for mono headphone drive. Its output coupling, isolation, bypass and stability components must be designed for 32Ω/64Ω loads and measured before headphones are connected.

## Current release state

The new TLC555 keyboard calculation, reference circuit, BOM direction and test documentation are now in the repository. The old PCB remains a placement-only concept and does not match the revised oscillator architecture. No complete KiCad schematic, pin-verified netlist, routed PCB, ERC/DRC report, Gerber set or physical prototype results are available yet.

**Status: prototype engineering package in progress; not approved for fabrication.**
