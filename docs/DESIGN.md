# Pocket Analog Synth — revised design brief

## Mechanical target and keyboard

Target the original 1968-era Stylophone body envelope: **155 × 96 × 35 mm overall**. The PCB outline concept is 151 × 92 mm to leave a small case lip/clearance; verify the actual enclosure and battery clip before ordering. Vintage examples are documented at about 155 × 96 × 35 mm. The keyboard has 20 chromatic notes from **A3 through E5**, inclusive: 12 white-note positions and 8 black-note positions. A wired conductive stylus touches the exposed copper key pads; a 2-pin 2.54 mm header provides KEY COMMON and AGND.

## Audio architecture

20-note resistor-selected CD40106B RC VCO -> filter -> DRIVE diode clipper -> PHASER all-pass stages -> MN3207 BBD delay/chorus -> wet/dry mixer -> LM386N-1 headphone amplifier -> 3.5 mm TRS socket. Mono is sent to left and right through separate output resistors. There is no speaker.

## Battery and power

Use one replaceable **9V PP3 battery** with a standard snap lead connected to a 2-pin 2.54 mm PCB header. Put the power switch in series with battery positive. Remove the old 2×AA and boost-converter arrangement. Generate a quiet analogue reference around half the battery rail (nominally 4.5 V) for the single-supply TL074 audio stages; the exact biasing and headroom must be checked against the chosen TL074 and BBD datasheets. Decouple each IC with 100 nF close to its supply pins and add bulk electrolytic capacitance at the battery entry. Keep the BBD clock and any switch-mode circuitry away from the VCO and audio input.

A 9V battery is convenient and matches the vintage format, but the BBD and LM386 draw more current than a bare oscillator. Battery runtime depends heavily on headphone load and listening level; measure it on a prototype rather than promising a fixed figure.

## Headphone output

U6 is an **LM386N-1 in DIP-8**. It provides a simple, widely available through-hole output stage and is powered from the 9V battery. Feed it from the MASTER volume control, AC-couple as required by the TI datasheet, and use the datasheet-recommended output stability network. Connect the mono output to TRS tip and ring through separate 100–220 ohm resistors; sleeve is AGND. Confirm level, noise, distortion, and thermal behavior with 32-ohm headphones before use. The LM386 is a power amplifier, so keep the MASTER control low at first to protect hearing.

## Effects and controls

- DELAY 100k linear: BBD wet/feedback amount, with a fixed feedback limiter.
- CHORUS 100k linear: LFO-to-clock modulation depth.
- PHASER 100k linear: wet mix / sweep depth.
- DRIVE 100k audio: gain into the diode clipping stage.
- MASTER 10k audio: headphone level.

One MN3207 1024-stage BBD gives short delay/chorus, not multi-second echoes. A single BBD is retained to keep cost and assembly complexity down.

## Hand-soldering strategy

- Use DIP-14/DIP-8 ICs in sockets where practical; no fine-pitch SMD ICs.
- Use 1/4 W axial resistors, radial through-hole capacitors, TO-92 transistors and DO-35 diodes.
- Use 2.54 mm headers for battery, stylus and panel-mounted pots/jacks where a part is mechanically awkward.
- Keep component spacing generous and label polarity/orientation on silkscreen.
- The exposed key pads are PCB copper, not soldered components. Remove solder mask only over those pads; apply a durable finish suitable for repeated stylus contact.
- Choose large through-hole footprints and avoid tiny 0603/0402 parts.

## Cost target

The under-$30 target applies only to bare 2-layer FR-4 PCB fabrication, not the assembled instrument, components, enclosure, battery, shipping or taxes. A roughly 151 × 92 mm board is larger than the previous concept and may cost more; PCBWay's live quote is authoritative.

## PCB rules and engineering status

2-layer FR-4, 1.6 mm, 1 oz copper, HASL (or ENIG only if a more durable exposed key surface is needed and the price is acceptable). Use a solid analogue ground return. Add test pads for battery, +9V, VREF, VCO, BBD clock, BBD in/out and headphone out.

**Not a production release.** The current KiCad file is only a component/key-pad placement concept: no routed copper, no completed schematic, no ERC/DRC. Verify all IC pinouts, bias networks, BBD filters and LM386 output network from exact manufacturer datasheets before routing or fabrication.