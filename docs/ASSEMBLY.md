# Assembly and first power-up

> Prototype procedure only. The repository does not yet contain a released schematic or routed board. Do not populate the current placement-concept PCB as a finished instrument.

## Before soldering
1. Use the revised TLC555 architecture and resistor network in hardware/REFERENCE_CIRCUIT.md and hardware/keyboard_values.csv. The earlier CD40106/pitch_targets design is superseded.
2. Verify every ordered part against its manufacturer datasheet and exact package suffix. Do not substitute MN-series and V-series BBD/clock parts without checking compatibility and pinout.
3. Dry-fit the battery holder, five pots, switch, jack, stylus cable and enclosure.
4. Check polarity, IC pin 1, electrolytic polarity, connector orientation and every resistor pair against the note table.
5. Use DIP sockets where practical. Leave the BBD, clock driver and LM386 uninstalled during initial rail checks.

## First power-up
1. Use a current-limited bench supply in place of the AA cells. Start at 2.4V input; confirm the boost output before installing audio ICs.
2. Check resistance from battery input to ground before applying power.
3. Verify the boost module's labelled VIN, GND, 5V and EN pads against the exact module revision. The module output is approximately 5.2V.
4. Check boost startup, output ripple and transient droop with an oscilloscope at both fresh and low battery voltage.
5. Build and test the TLC555 oscillator alone. Confirm no oscillation with the stylus idle, and confirm each key starts a stable note.
6. Measure all 20 notes with a frequency counter/audio analyser. Adjust global tuning first, then individual resistor pairs if needed.
7. Add VREF, audio buffer, drive and phaser one section at a time.
8. Build the V3102D/V3207D circuit from the manufacturer's exact application diagram. Confirm clock frequency, delay, bias and output filtering.
9. Test the LM386 output into dummy loads first. Check DC offset, oscillation, clipping and power-on/off transients.
10. Set MASTER to minimum before connecting headphones. Increase level slowly.

## Hand-soldering
- Fit resistors, diodes and IC sockets first; then capacitors, connectors and panel hardware.
- Clean flux from high-impedance oscillator/key-sense nodes.
- Keep boost switching-current loops short and away from the timing capacitor, stylus input and BBD audio input.
- Do not hot-plug ICs while powered.

## Mechanical inspection
Check stylus access to all 20 pads, cable strain relief, jack retention, control clearance, battery replacement and insulation from exposed copper. The 155 × 96 × 35mm enclosure is a target, not a verified mechanical fit.
