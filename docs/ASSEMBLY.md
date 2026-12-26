# Assembly and first power-up

> Prototype procedure only. The repository does not yet contain a released schematic or routed board. Do not populate the current placement-concept PCB as a finished instrument.

## Before soldering
1. Confirm the PCB and schematic revisions match. Do not treat the current placement-concept PCB as a complete circuit.
2. Verify every ordered part against its manufacturer datasheet and the locked parts-selection note. Do not substitute MN-series and V-series BBD/clock parts without checking compatibility and pinout.
3. Dry-fit the battery holder, five pots, switch, jack, stylus cable and enclosure.
4. Check polarity, IC pin 1, transistor pinout, electrolytic polarity and connector orientation.
5. Use DIP sockets where practical. Leave the BBD, clock driver and LM386 uninstalled during initial rail checks.

## First power-up
1. Use a current-limited bench supply in place of the AA cells. Start at 2.4 V; set a conservative current limit only after the completed design's expected current is documented.
2. Check resistance from battery input to ground before applying power.
3. Verify the boost module's VIN, GND, 5V and EN pads against its own silkscreen. Do not infer pin order from the orientation of the module connector.
4. The Adafruit MiniBoost 4654 is specified for 5.2 V output. Confirm that every connected device is within its voltage limits before connecting the audio board.
5. Check boost startup, output ripple and transient droop with an oscilloscope. Confirm the rail is quiet enough before installing audio ICs.
6. Install and test oscillator, VREF, filters, BBD clock/delay and headphone stages one section at a time.
7. Test the headphone output into dummy loads first. Check DC offset, oscillation, clipping and power-on/off transients.
8. Set MASTER to minimum before connecting headphones. Increase level slowly.

## Hand-soldering
- Fit resistors, diodes and IC sockets first; then capacitors, connectors and panel hardware.
- Clean flux from high-impedance oscillator/key-sense nodes.
- Keep boost switching-current loops short and away from the timing capacitor, stylus input and BBD audio input.
- Do not hot-plug ICs while powered.

## Mechanical inspection
Check stylus access to all 20 pads, cable strain relief, jack retention, control clearance, battery replacement and insulation from exposed copper. The 155 × 96 × 35 mm enclosure is a target, not a verified mechanical fit.
