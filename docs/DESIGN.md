# Pocket Analog Synth — 2×AA production-intent design

## Mechanical and playing layout

Target enclosure envelope: **155 × 96 × 35 mm overall**, inspired by the original Stylophone. PCB outline target 151 × 92 mm, subject to enclosure and battery-holder fit. Keyboard: 20 chromatic copper pads from **A3 through E5** (12 white positions and 8 black positions), played with a wired conductive stylus. The stylus lead plugs into a keyed 2-pin header. Place pads in a conventional piano layout with consistent spacing and enough exposed copper area for reliable contact. Add a small guard/ground border around the key field and keep boost-converter switching traces away from it.

## Power architecture: two AA cells

Use **2×AA alkaline or NiMH cells in series**. Nominal input is 3.0V alkaline or 2.4V NiMH; design for the full discharge range. A boost converter creates a regulated **5.0V analogue rail**. Do not use the old 9V PP3 arrangement.

Use a low-noise boost stage with adequate input-current capability at depleted-cell voltage. A switching converter is electrically noisy: give it its own input/output capacitors, an LC or ferrite/RC post-filter as validated, a compact switching-current loop, and a separate quiet analogue return. Put the converter near the battery connector and far from the VCO, stylus pads, BBD input and headphone input. The 5V rail must remain in regulation during loud headphone transients. Add reverse-polarity protection, an accessible power switch, bulk capacitance and 100nF local bypass at each IC.

The 5V rail is compatible with the MN3200-series BBD (MN3207 operating range 4–10V) and MN3102/V3102 clock driver (4–10V), and with the LM386 (minimum 4V). Use **MCP6004-I/P DIP-14** low-voltage op-amps instead of TL074: MCP6004 is designed for low-voltage single-supply operation and is available in a hand-solderable through-hole package. The 5V analogue reference is approximately 2.5V, buffered and bypassed; it is a signal bias reference, not the power ground.

## Audio signal chain

20-note CD40106B RC oscillator -> tone-shaping filter -> DRIVE gain/diode clipping -> four-stage PHASER all-pass network -> MN3207/V3207 BBD delay line with input/output filtering -> dry/wet mixer -> LM386N-1 headphone driver -> 3.5mm TRS socket. Mono output is sent to tip and ring through separate resistors. No speaker.

The MN3207 is a 1024-stage BBD with a maximum delay around 51.2ms at the lowest specified clock rate; this is useful for chorus/flanging and short slap, not long repeats. Use a current-production V3207D/V3102D pair if sourcing permits; do not design around unverified vintage NOS stock. Verify the exact manufacturer's pinout and application circuit before freezing the schematic.

## Pitch and playability requirements

A CD40106 RC oscillator is inexpensive but its pitch depends on thresholds, timing capacitor, resistor tolerance, leakage and supply. The key resistor values are **not production-calibrated by calculation alone**. Design for:
- one global tuning trimmer covering oscillator reference pitch;
- 1% resistor network with individual per-note calibration pads/trim provision;
- a stable low-leakage timing capacitor (C0G/NP0);
- high input impedance at the key contact and a defined idle state so an open stylus does not squeal or drift;
- note-to-note tuning within ±10 cents after calibration across A3–E5;
- no double-trigger or audible pitch jumps when the stylus moves between adjacent keys;
- contact surfaces with durable ENIG or other suitable finish; test wear and oxidation.

Consider an optional small glide/portamento control only if it does not compromise note tracking. The basic instrument is monophonic and should play one note at a time.

## Headphone stage

Use LM386N-1 in DIP-8 as a low-part-count headphone driver, powered from the regulated 5V rail (the part's specified minimum supply is 4V). Feed from MASTER volume through the recommended input coupling network. Include the datasheet-recommended bypass and output stability network, output coupling capacitor selected for 32Ω low-frequency response, and separate series resistors to TRS tip/ring. Sleeve is analogue ground. Verify no oscillation with 32Ω/64Ω headphones, check output noise and distortion, and limit maximum level. Master volume must power up at minimum or use a sensible attenuation arrangement to avoid startling headphone pops.

## Effects controls

- DELAY 100k linear: wet return/feedback, with fixed feedback limiting.
- CHORUS 100k linear: LFO-to-BBD clock modulation depth.
- PHASER 100k linear: wet mix/sweep depth.
- DRIVE 100k audio: preamp gain into antiparallel 1N4148 clipping.
- MASTER 10k audio: headphone level.

Use four MCP6004 op-amp channels across the phaser/filter/mixer stages as allocated in the final schematic; add a second DIP-14 MCP6004 if the verified design needs more stages. Keep audio levels within the op-amp input/output range around the 2.5V reference.

## Hand assembly

- DIP-14/DIP-8 ICs in sockets where practical.
- Axial 1/4W resistors, radial electrolytic/film/ceramic capacitors, TO-92 transistors, DO-35 diodes.
- Through-hole 2.54mm headers for battery holder, stylus lead, switch and panel controls.
- Use larger 0.8mm drills and generous spacing; label polarity and pin 1.
- Exposed key pads are bare finished copper areas, not soldered components.
- Keep the boost module/power section physically separate from the audio section.

## Validation required before production

1. Complete KiCad schematic and annotate every component/value/footprint.
2. Verify every IC pin against the exact selected manufacturer's datasheet and build a simulation/bench prototype.
3. Calibrate all 20 pitches; document note frequencies and cents error.
4. Measure boost ripple at full load, BBD clock feedthrough, output noise, THD and headphone power.
5. Test 32Ω and 64Ω headphones, low battery cutoff, alkaline and NiMH cells, and startup/shutdown pops.
6. KiCad ERC and DRC clean, no unconnected nets, correct clearances, solder mask openings, silkscreen and test points.
7. Verify the board fits the case with the battery holder, jack, switch and pots; confirm stylus cable strain relief.
8. Order a small prototype run and perform an actual play test before production.

**Status: engineering proposal only, not a fabrication release.**