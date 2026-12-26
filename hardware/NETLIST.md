# First-pass connection plan — revised 20-note / 9V / headphone version

This is a wiring guide, not a verified production netlist. Confirm every IC pin against the exact manufacturer datasheet before wiring.

## Power
- One 9V PP3 battery via snap lead and 2-pin header J1.
- J2 is a panel power switch in series with battery positive.
- +9V feeds CD40106B, MN3102/MN3207 and LM386N-1 within their datasheet limits.
- Generate a quiet VREF near half-supply for the single-supply audio op-amp stages; do not assume AGND and VREF are interchangeable.
- 100 nF local decoupling at every IC; bulk electrolytic at power entry.
- Remove the old 2×AA holder and external boost module entirely.

## 20-note pitch VCO
- U1A (CD40106B) is the RC relaxation oscillator. Timing capacitor from input to AGND; timing resistor network from output to input.
- Each of 20 key pads switches one calibrated pitch resistor into the timing network when touched by the stylus connected to KEY COMMON.
- Keyboard range: A3, A#3, B3, C4, C#4, D4, D#4, E4, F4, F#4, G4, G#4, A4, A#4, B4, C5, C#5, D5, D#5, E5.
- Use 1% resistors; values must be calculated for the final timing capacitor and calibrated against a tuner. The previous 13-note table must not be reused unchanged.
- Add a fixed series resistor so a shorted key contact cannot damage U1.

## Modulation and BBD
- U1B is a slow LFO. CHORUS controls modulation depth into the MN3102 clock control node.
- U3 MN3102 drives U4 MN3207. Follow exact datasheets for clock pins, bias, supply and maximum clock frequency.
- Add BBD input pre-emphasis/anti-alias and output de-emphasis/reconstruction filters.
- DELAY adjusts wet return/feedback. A fixed resistor must limit feedback; the pot must not short BBD output to input.
- One BBD provides short delay/chorus only.

## Phaser and overdrive
- DRIVE controls preamp gain. Antiparallel 1N4148 diodes clip the signal; a series resistor limits diode current.
- PHASER controls wet/dry mix through four all-pass sections and an LFO sweep. Two TL074 packages are budgeted.
- Bias the TL074 stages around VREF and verify input common-mode/output swing on a single 9V rail.
- Mix dry and wet paths before the headphone amplifier.

## Headphone output
- P5 MASTER feeds U6 LM386N-1 through the recommended input coupling/bias network.
- Implement the LM386 datasheet's bypass and output stability components; AC-couple the output as specified.
- Feed TRS tip and ring from the mono output through separate 100–220 ohm resistors; sleeve to AGND.
- Start with MASTER at minimum and validate with 32-ohm headphones. The LM386 can produce levels that may damage hearing.

## Key pad pitch resistor calibration
Use a tuner and adjust each key's 1% resistor against equal temperament after the oscillator is built. Do not treat nominal theoretical values as production values: Schmitt threshold, capacitor tolerance and board leakage all affect pitch.