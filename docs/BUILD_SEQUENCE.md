# Build sequence and hold points

1. Assemble the power section alone. Verify the two-AA input range, switch polarity, module pad labels and 5.2V output with a current-limited supply before using cells.
2. Build U1 TLC555 keyboard oscillator on a breadboard or small prototype. Use the supplied resistor networks and 10nF C0G timing capacitor. Measure all 20 pitches with a frequency counter.
3. Tune global A4 using the series timing trim. If any individual note remains outside ±10 cents, correct that key's resistor pair and record the measured replacement values.
4. Add the VREF buffer and audio coupling/buffer stage. Check DC bias and clipping.
5. Add DRIVE and verify maximum clip current.
6. Add the four all-pass stages; confirm the sweep/mix response on a scope or audio analyser. The documented fixed network is a phase effect, not a swept phaser.
7. Build the V3102D/V3207D circuit from the exact manufacturer application circuit. Verify clock frequency, delay, bias and output filtering before connecting it to the rest of the audio chain.
8. Add the bounded chorus LFO only after clock modulation limits are proven.
9. Add the LM386N-1 stage with a dummy load. Measure output power, distortion, DC offset, oscillation and turn-on/off transients.
10. Only after the breadboard passes, create the KiCad schematic, assign footprints, route the PCB, run ERC/DRC, generate Gerbers/drills/BOM/assembly drawing, and fit the mechanical enclosure.

**Never skip from the current repository PCB straight to fabrication.**
