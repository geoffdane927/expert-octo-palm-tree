# Pocket Analog Synth — 2×AA design brief

## Mechanical and playing layout

Target enclosure: **155 × 96 × 35 mm overall**. PCB outline target: 151 × 92 mm, still subject to a real enclosure and battery-holder fit check. The keyboard has 20 chromatic exposed-copper pads from **A3 through E5**, played with a wired conductive stylus. Use consistent key spacing, a durable ENIG finish and a defined idle state for the stylus input. Keep converter switching currents away from the oscillator timing node, key field and BBD input.

## Power architecture

Use **2×AA alkaline or NiMH cells in series** (nominal 3.0 V alkaline / 2.4 V NiMH). The selected boost module baseline is the **Adafruit MiniBoost 5V / TPS61023, product 4654**. Its output is specified as approximately **5.2 V**, not exactly 5.000 V. Its input range supports the two-cell voltage range, but available output current depends on cell voltage, cell internal resistance and efficiency. Do not assume the advertised 1 A output is available from two AA cells.

The module has VIN, GND, 5V and EN connections. Confirm the pad order from the exact module's silkscreen before wiring or freezing the PCB connector footprint. Its EN input is active high. The current generic 1×4 PCB connector is only a placement concept, not a validated pinout.

Keep the boost module near the battery connector and away from the VCO, stylus pads, BBD input and headphone input. Validate an LC/ferrite post-filter and grounding strategy with an oscilloscope. The final circuit needs reverse-polarity protection, local decoupling and a documented current budget. The module's 5.2 V output is within the stated supply range of the selected MCP6004, V3102D/V3207D and LM386N-1 parts, but all connected parts and signal swings must be checked against their exact datasheets.

Use **MCP6004-I/P DIP-14** low-voltage op-amps instead of TL074. It is a 1.8–6.0 V, rail-to-rail, 1 MHz general-purpose op amp. Its 0.6 V/µs slew rate and 1 MHz gain-bandwidth mean it must not be assumed suitable for every gain/filter stage. The final schematic must allocate enough channels and verify bandwidth, slew rate, output swing and stability. A second package may be needed.

Generate a quiet signal reference around half the analogue rail (about 2.6 V from a 5.2 V supply), buffered and bypassed. This is a signal bias reference, not power ground. Keep AGND return currents controlled.

## Audio signal chain

Intended signal path:

20-note CD40106B RC oscillator → tone-shaping filter → DRIVE gain/diode clipping → four-stage PHASER all-pass network → V3102D clock driver + V3207D BBD delay line and filters → dry/wet mix → LM386N-1 headphone amplifier → 3.5 mm TRS jack.

The Coolaudio V3207D is a 1024-stage BBD with 2.56–51.2 ms delay range and 4–10 V supply range. Pair it with the V3102D clock driver and use the manufacturer's application circuit, biasing and pinout. Do not mix V3102D with unrelated MN3000-series BBDs. The short delay is suitable for chorus/flanging and short slap, not long echo repeats.

## Pitch and playability

The CD40106 RC oscillator is inexpensive, but frequency depends on Schmitt thresholds, capacitor value, resistor tolerance, loading, leakage, temperature and supply. The included hardware/pitch_targets.csv and tools/pitch_table.py use a simplified 2.2RC approximation to create starting values only. They are not calibrated resistor values and must not be treated as final tuning data.

Design for:
- global tuning adjustment;
- individual per-note calibration provision;
- stable low-leakage C0G/NP0 timing capacitor;
- high-impedance key sensing and a defined no-touch state;
- all 20 notes within ±10 cents after calibration;
- no missed notes, double-triggering or unstable pitch while moving between pads.

The actual oscillator topology and note-selection network must be captured in a complete schematic before resistor values and footprints are frozen.

## Headphone stage

Use LM386N-1 DIP-8 only after checking its datasheet circuit. Its specified supply range is 4–12 V, so the nominal 5.2 V rail is within range. It is a mono power amplifier, not a headphone-specific IC. Calculate the output coupling capacitor and isolation resistors for the intended 32 Ω and 64 Ω loads. Include the recommended bypass and stability network, measure DC offset and oscillation, and limit maximum listening level. Mono is duplicated to TRS tip and ring through separate resistors; sleeve is AGND.

## Controls and effects

- DELAY: wet return/feedback with a fixed feedback limit.
- CHORUS: bounded LFO-to-BBD clock modulation depth.
- PHASER: wet mix/sweep depth.
- DRIVE: preamp gain into an antiparallel 1N4148 clipping network with current limiting.
- MASTER: headphone level control.

The final circuit must define actual potentiometer values/tapers, all filter values, VREF implementation, BBD biasing, clock range and channel allocation. These are not yet frozen.

## Hand assembly

Prefer DIP-14/DIP-8 sockets, axial resistors, radial capacitors, TO-92 transistors, DO-35 diodes and through-hole connectors. Use generous spacing, clearly mark polarity and pin 1, and keep the boost module physically separated from the audio section. The exposed keys are finished copper pads, not soldered components.

## Production validation

1. Complete a pin-verified KiCad schematic and electrical netlist.
2. Verify all IC pinouts and operating limits against the exact manufacturer datasheets.
3. Route the PCB and run ERC/DRC; review every warning and eliminate all errors.
4. Measure all 20 pitches and record cents error.
5. Measure boost ripple/transients, BBD clock feedthrough, noise, THD and headphone output into 32 Ω/64 Ω loads.
6. Test alkaline and NiMH cells at fresh and depleted voltages; measure runtime and OFF current.
7. Verify enclosure, holder, jack, switch, controls and stylus fit.
8. Fabricate a prototype and complete an extended play test before production.

**Status: engineering design brief only. The current PCB is not a manufacturing release.**