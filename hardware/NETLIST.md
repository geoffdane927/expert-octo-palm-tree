# First-pass connection plan

This is a schematic-capture guide, not a verified production netlist. Confirm every IC pin against the exact manufacturer datasheet before wiring.

## Rails
- +9VA: regulated boost output.
- AGND: analogue ground.
- 100 nF local decoupling at every IC; 47–100 uF bulk at power entry.
- 2xAA holder feeds the external boost module input, never the 9 V rail directly.

## Pitch VCO
- U1A (CD40106B) is the RC relaxation oscillator. Timing capacitor from input to AGND; timing resistor network from output to input.
- Each of 13 pads switches one calibrated resistor into the pitch-select network. Probe wire connects KEY COMMON to the selected pad.
- Starting equal-temperament resistor values, to be calibrated for the actual oscillator: C4 100k, C#4 94.4k, D4 89.1k, D#4 84.1k, E4 79.4k, F4 75.0k, F#4 70.7k, G4 66.7k, G#4 63.0k, A4 59.5k, A#4 56.1k, B4 53.0k, C5 50.0k.
- Add a fixed series resistor so a shorted key contact cannot damage U1.

## Modulation and BBD
- U1B is a slow LFO. CHORUS controls modulation depth into the MN3102 clock control node.
- U3 MN3102 drives U4 MN3207. Follow manufacturer datasheets for clock pins, supply, bias and maximum clock frequency.
- Add BBD input pre-emphasis/anti-alias and output de-emphasis/reconstruction filters.
- DELAY adjusts wet return/feedback. A fixed resistor must limit feedback; the pot must not short BBD output to input.
- One BBD provides short delay/chorus only.

## Phaser and overdrive
- DRIVE controls preamp gain. Antiparallel 1N4148 diodes clip the signal; a series resistor limits diode current.
- PHASER controls wet/dry mix through four all-pass sections and an LFO sweep. Two TL074 packages are budgeted.
- Mix dry and wet paths before the headphone buffer.

## Output
- MASTER 10k audio taper controls level. AC-couple output and validate buffer with intended headphone impedance.
- TRS tip and ring each receive mono through separate 100–220 ohm resistors; sleeve to AGND.
