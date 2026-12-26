# Pocket Analog Synth — design brief

## Scope

A compact battery-powered monophonic analogue synthesizer with a 13-key chromatic piano-style conductive keyboard and four continuously adjustable analogue effects. Touch a key pad with a wired conductive probe connected to KEY COMMON. Effect controls are potentiometers only: DELAY, CHORUS, PHASER and DRIVE. MASTER is a fifth potentiometer for headphone level. No MCU, firmware, DSP or digital audio.

## Signal chain

13-note resistor-key contact -> CD40106 RC VCO -> active low-pass -> DRIVE diode clipper -> PHASER all-pass stages -> MN3207 BBD -> output mixer -> headphone buffer -> 3.5 mm TRS.

The CHORUS LFO modulates the MN3102 clock. DELAY adjusts BBD feedback/wet return. One MN3207 (1024 stages) gives short BBD delay/chorus, not multi-second echo. Longer delay requires additional BBD stages and increases cost/noise.

## Analogue implementation

- U1: CD40106B hex Schmitt inverter. One section is the pitch VCO; another is the slow modulation oscillator.
- 13 key contacts each switch a pitch-setting resistor into the VCO timing network. Use 1% resistors and calibrate all notes against a tuner; resistor values are starting points, not guaranteed equal temperament.
- U2: TL074 quad JFET op amp for filter, phaser/mix and buffers. A second TL074 is expected for a practical four-stage phaser plus buffering.
- U3: MN3102 clock driver; U4: MN3207 1024-stage bucket-brigade delay line. Follow exact datasheets for pinout, bias, clock limits and filters.
- Q1/Q2: 2N3904 gain/buffer stages. D1/D2: antiparallel 1N4148 clipping pair.
- Power: 2 AA cells feed an external 3 V-to-9 V boost module. Only regulated 9 V powers the analogue rail. Keep the boost module away from the BBD and VCO timing node.

## Controls

P1 DELAY 100k linear: BBD wet/feedback amount, with fixed feedback limiter.
P2 CHORUS 100k linear: LFO-to-clock modulation depth.
P3 PHASER 100k linear: wet mix / sweep depth.
P4 DRIVE 100k audio: gain into clipping stage.
P5 MASTER 10k audio: headphone level.

## Keyboard

13 exposed-copper pads in a piano layout: eight white-key pads and five raised black-key pads, C4 through C5. A 2-pin 2.54 mm header accepts a normal Dupont jumper as the probe; the second pin is AGND. Key contacts switch calibrated resistors into the VCO timing network. Add a fixed series resistor to protect the oscillator from shorts.

## Output

3.5 mm TRS headphone jack, mono duplicated to left and right through separate 100–220 ohm resistors. Sleeve is AGND. AC-couple the output and validate the buffer with 32-ohm headphones. No speaker or speaker amplifier.

## Cost target

The under-$30 target applies to bare 2-layer PCB fabrication only, not the assembled synth. Components, battery holder, boost module, potentiometers, jacks, shipping, taxes and assembly are extra. A roughly 100 x 70 mm 2-layer FR-4 board is a reasonable low-cost quote target; PCBWay's live quote determines the actual price.

## PCB rules

2-layer FR-4, 1.6 mm, 1 oz copper, HASL. Keep BBD clock and boost switch node away from VCO timing/audio input. Use a solid analogue ground return. Decouple every IC with 100 nF at supply pins and 47–100 uF at power entry. Add test pads for +9VA, AGND, VCO, BBD clock, BBD in/out and headphone out. Expose key pads by removing solder mask.

## Engineering status — do not order yet

This is a first-pass concept package, not a manufacturing release. The PCB placement concept is not fully routed. Before fabrication, enter and verify the complete KiCad schematic, check exact component datasheets and footprints, route the board, pass ERC/DRC, and bench-test VCO/BBD/phaser values. The MN3207 delay is short and the circuit is not a clone of the Stylophone waveform; it is a new analogue synth voice with buzzy square/pulse character.