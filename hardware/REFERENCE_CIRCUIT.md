# Reference circuit — revised TLC555 architecture

This is the first complete *electrical architecture* for the keyboard oscillator and the core audio/power interfaces. It supersedes the earlier CD40106 2.2RC pitch spreadsheet. It is not yet a KiCad-verified schematic or a manufacturing netlist. Effects-stage values that depend on the V3207 application circuit are called out separately rather than guessed.

## 1. Power

- BT1: two AA cells in series, alkaline or NiMH. Never mix cell chemistries, brands, ages or charge states.
- SW1: SPST disconnect in series with battery positive.
- U7: Adafruit MiniBoost 4654 (TPS61023) module. Connect the exact module's labelled VIN, GND, 5V and EN pads; the four pads are ordered VIN, GND, 5V, EN in the official board image. The module output is nominal 5.2V.
- C1: 100uF/10V low-ESR bulk capacitor from +5V_A to AGND at the audio board entry.
- C2: 100nF ceramic from +5V_A to AGND at each IC supply pin pair.
- C3: 10uF/10V from +5V_A to AGND near the BBD.
- TP1: BAT+, TP2: +5V_A, TP3: AGND, TP4: VREF, TP5: VCO_OUT, TP6: BBD_CLK.
- Add a resettable fuse or a correctly rated series protection element only after battery fault current and voltage-drop requirements are calculated. Reverse-polarity protection is required before a release board; do not assume the module provides it.

The Adafruit module is documented for 2–5V input. Its own measured maximum output current is 500mA at 2.5V input and 800mA at 3.0V input; this is a converter capability, not a guarantee that AA cells can sustain that current. Design to a measured load budget, not the module's headline 1A rating.

## 2. Stylus VCO — U1 TLC555CP

Use TLC555CP, PDIP-8, rather than a bipolar NE555 or the earlier CD40106 concept. It operates from 2V to 15V and has a low-power CMOS output.

Pin connections:
- Pin 1 GND -> AGND.
- Pin 2 TRIG tied to pin 6 THRES; net KEY_TIMING.
- Pin 3 OUT -> net VCO_SQUARE.
- Pin 4 RESET -> +5V_A.
- Pin 5 CTRL -> C4 10nF C0G -> AGND.
- Pin 6 THRES -> KEY_TIMING.
- Pin 7 DISCH -> net KEY_DISCH.
- Pin 8 VDD -> +5V_A.
- C5 10nF C0G from KEY_TIMING to AGND.
- R_A 10.0k 0.1% from +5V_A to KEY_DISCH.
- U1 decoupling: 100nF ceramic and 1uF electrolytic directly across pins 8 and 1.

The stylus is a wired probe connected to KEY_TIMING. Each of the 20 exposed copper pads connects to KEY_DISCH through its own two-resistor series or parallel network listed in hardware/keyboard_values.csv. Touching one pad selects that resistance as R_B in the standard TLC555 astable circuit. No body-current path is required. When no pad is touched, the timing node is open and the oscillator stops after its current cycle.

Frequency model:
  f = 1.44 / ((R_A + 2 R_B) C)

R_A = 10.0k and C = 10nF. The CSV uses E96 resistor pairs to approximate each ideal R_B to better than 0.2 cents in the ideal mathematical model. Use 0.1% metal-film resistors, a 1% or better C0G timing capacitor, and a small global tuning trim in series with R_A. Real threshold ratios, parasitics, stylus capacitance, temperature and supply behaviour must be measured; the nominal model does not guarantee ±10 cents.

## 3. VREF and audio input

- R_V1 = 47k from +5V_A to VREF_RAW.
- R_V2 = 47k from VREF_RAW to AGND.
- C_V1 = 47uF and C_V2 = 100nF from VREF_RAW to AGND.
- U2A MCP6004 is a unity-gain buffer: non-inverting input to VREF_RAW, inverting input tied to output; output is VREF.
- C6 = 1uF film/electrolytic coupling capacitor from VCO_SQUARE to AUDIO_IN.
- R_IN = 100k from AUDIO_IN to VREF.
- U2B is the audio input buffer/gain stage. Keep every signal within the MCP6004 input/output common-mode range and use a 1MHz GBW budget; do not use it as a power driver.

## 4. Overdrive

- P4 DRIVE: 100k linear potentiometer controls U2B closed-loop gain.
- Use a fixed minimum feedback resistor so gain cannot reach infinity.
- D1/D2: 1N4148 antiparallel clipping pair, connected across the defined feedback/clip node through a current-limiting resistor.
- The final schematic must state the exact gain limits and clip current. The pot and diode pair must not be wired directly across an op-amp output without a resistor.

## 5. Phaser

Use four cascaded first-order all-pass op-amp stages around VREF. Each stage follows the standard all-pass topology: two equal resistors in the inverting path, with the RC network on the non-inverting input. The transfer magnitude is nominally unity and phase changes with frequency. Starting values: R1a=R1b=39k, R=39k, C=10nF per stage (corner about 408Hz). U3 MCP6004 provides four stages. P3 PHASER controls wet/dry mix.

This gives a fixed-frequency four-stage phase network. A swept phaser requires a low-frequency oscillator and four matched voltage-controlled resistances (or a 4-gang control). Do not claim the LFO-swept version is implemented until those control elements and their bias network are added and tested.

## 6. BBD delay / chorus core

Use one Coolaudio V3102D clock generator and one Coolaudio V3207D BBD, both DIP-8, with the V3207's own application circuit and filters.

V3102D pins:
- 1 VDD -> +5V_A
- 2 CP1 -> V3207D pin 2 (CP4)
- 3 VSS -> AGND
- 4 CP2 -> V3207D pin 6 (CP2)
- 5 RCext3 -> timing capacitor node per the manufacturer application circuit
- 6 RCext2 -> timing resistor node per the manufacturer application circuit
- 7 RCext1 -> timing resistor/capacitor node per the manufacturer application circuit
- 8 VGG -> V3207D pin 4 (VGG)

V3207D pins:
- 1 GND -> AGND
- 2 CP4 <- V3102D pin 2
- 3 IN <- filtered, VREF-biased audio input
- 4 VGG <- V3102D pin 8
- 5 VDD -> +5V_A
- 6 CP2 <- V3102D pin 4
- 7 OUT1 -> manufacturer output mixing/filter network
- 8 OUT2 -> manufacturer output mixing/filter network

Clock timing components: start from the Coolaudio reference network (180k resistor and 68pF capacitor) and the complete V3207 application circuit. P1 DELAY varies the V3102 RC resistance only within a range proven to keep the clock inside 10–200kHz. Include anti-alias/input and reconstruction/output filters, the SG bias network, output coupling capacitors, and local decoupling exactly as in the manufacturer application. Do not connect the BBD output pins straight to the headphone amplifier.

The V3207 has 1024 stages and 2.56–51.2ms delay capability. This is short delay: suitable for chorus/flanging and short slap, not long echo.

A true chorus requires clock modulation. The final design must include a bounded LFO-to-clock control, with hard limits so the clock never leaves the V3207 range. The current board does not implement that modulation.

## 7. Headphone output

Use LM386N-1 DIP-8 only after its data-sheet application network is reproduced:
- Pin 6 -> +5V_A; pin 4 -> AGND.
- Pin 2 -> AGND (or the exact reference input bias network).
- Pin 3 <- MASTER wiper through input coupling capacitor.
- Pin 5 -> output coupling capacitor and headphone output network.
- Pins 1 and 8 left open for gain 20 initially; use the manufacturer's bypass capacitor on pin 7.
- Output coupling and isolation resistors must be calculated for the chosen 32/64-ohm headphones. Duplicate mono to TRS tip and ring through separate resistors; sleeve -> AGND.
- Verify no oscillation, DC offset, excessive output level, or damaging turn-on/off transient into dummy loads before headphones are used.

## 8. Control assignments

P1 DELAY: V3102 timing resistance.
P2 CHORUS: bounded clock-modulation depth (not populated until the LFO/FET circuit is finalized).
P3 PHASER: wet/dry mix.
P4 DRIVE: preamp gain/diode clipping depth.
P5 MASTER: headphone level.

## 9. What is still not released

This reference is enough to establish a corrected VCO, keyboard resistor network, VREF, BBD pin mapping and headphone interface architecture. It is not a production schematic. The exact complete BBD filters, clock modulation, LM386 stability network, op-amp pin allocation, component footprints and all PCB connectivity must be drawn in KiCad and reviewed. The existing PCB is only a placement concept and must be redesigned around this architecture.


## 10. Datasheet-network implementation notes

### V3207D / V3102D clock and BBD

Use the combined Coolaudio V3207 application diagram as the source of truth. It shows the V3102D timing network (180kΩ and 68pF), 100nF decoupling at both ICs, and 10uF bulk decoupling. The V3207 input bias node uses 47kΩ/47kΩ to VCC1/ground and a 10uF coupling capacitor to the SG input. The two BBD outputs each use 5.6kΩ series mixing resistors and 100kΩ shunts to ground; the summed node has 220nF to ground and 10uF output coupling. Preserve the reference diagram's polarity and exact node order when drawing the KiCad schematic. This is the manufacturer's reference application, not a complete effects pedal circuit; add suitable anti-alias/reconstruction filtering and buffering around it.

### LM386N-1 output network

For the first low-gain prototype, leave pins 1 and 8 open (gain 20). Use a 10uF bypass capacitor from pin 7 to AGND. Use a 220uF/10V electrolytic output coupling capacitor with its positive terminal toward pin 5. Fit the TI-recommended Zobel network as 10Ω in series with 47nF from pin 5 to AGND. Feed TRS tip and ring through separate 100Ω isolation resistors. This creates a conservative mono headphone output; verify response and output level with 32Ω and 64Ω dummy loads. Do not raise LM386 gain or remove the isolation resistors without repeating the stability and hearing-safety tests.

### Phaser topology

Each first-order all-pass stage uses two equal 39kΩ resistors: one from stage input to the inverting node and one from output back to that node. The non-inverting input receives the RC phase network: 39kΩ from stage input to the non-inverting node and 10nF from that node to VREF. Cascade four stages, each with its own MCP6004 channel. This is a fixed all-pass network. The P3 pot mixes dry and phase-shifted paths. A moving notch/swept phaser is a separate future circuit and is not represented as complete.
