# Reference circuit — current schematic implementation

This document describes the circuit presently captured in `hardware/pocket_analog_synth.kicad_sch`. It is a design reference, not a substitute for measuring the assembled instrument. The schematic exports successfully, ERC reports zero errors/warnings, and both generated PCBs pass DRC; analog performance and mechanical fit still need prototype validation.

## 1. Battery and boost supply

- BT1: two AA cells in series (alkaline or NiMH). Do not mix cell chemistries, brands, ages or charge states.
- D2 is an SS14 Schottky diode in series with BT1 positive: BT1 pin 1 BAT_IN -> D2 pin 2 anode; D2 pin 1 cathode -> BAT_RAW -> SW1 pin 1. This blocks reverse-polarity battery insertion.
- SW1 disconnects protected battery positive; SW1 pin 2 BAT_SW feeds both MCP1640 VIN and EN.
- U7: MCP1640BT-I/CHY, SOT-23-6. Pin 1 SW = BOOST_SW; pin 2 GND = AGND; pin 3 EN = BAT_SW; pin 4 FB = BOOST_FB; pin 5 VOUT = +5V_RAW; pin 6 VIN = BAT_SW.
- L1 = 4.7µH from BAT_SW to BOOST_SW. C_BOOST_IN1 = 10µF from BAT_SW to AGND. C_BOOST_OUT1 and C_BOOST_OUT2 = 22µF each from +5V_RAW to AGND.
- R_BOOST_TOP1 = 324kΩ from +5V_RAW to BOOST_FB; R_BOOST_BOTTOM1 = 100kΩ from BOOST_FB to AGND. With the MCP1640's 1.21V feedback reference this sets approximately 5.13V.
- R_EN_PULLDOWN1 = 100kΩ from BAT_SW to AGND. FB1 isolates +5V_RAW from +5V_A; C_BOOST1=10µF and C_ANALOG_HF1=100nF decouple the analog rail.
- Keep the switching-current loop (input capacitor, inductor, IC and output capacitors) compact and away from VCO timing, VREF and BBD input nodes. Measure ripple, load current and battery sag.

The MCP1640 SOT-23-6 pin assignment and 1.21V feedback reference follow Microchip's data sheet. The device supports one-, two- and three-cell alkaline/NiMH supplies and starts from low input voltage. See the [Microchip data sheet](https://ww1.microchip.com/downloads/aemDocuments/documents/APID/ProductDocuments/DataSheets/MCP1640-Family-Data-Sheet-DS20002234E.pdf).

## 2. Stylus VCO — U1 TLC555CP

- Pin 1 GND = AGND; pin 2 TRIG and pin 6 THRES = KEY_TIMING; pin 3 OUT = VCO_SQUARE; pin 4 RESET = +5V_A; pin 5 CTRL = CTRL_CAP; pin 7 DISCH = KEY_DISCH; pin 8 VDD = +5V_A.
- C_TIMING1 = 10nF from KEY_TIMING to AGND; C_CTRL1 = 10nF from CTRL_CAP to AGND.
- R_A1 = 7.5kΩ in series with P6, a 5kΩ 10-turn calibration trimmer. The nominal calculation assumes 10kΩ total R_A1 at the trim midpoint.
- J2 pin 1 connects the stylus to KEY_TIMING; J2 pin 2 is AGND. Each of the 20 copper key pads connects to KEY_DISCH through its own two-resistor E96 network. The 40 resistors are 0805 0.1% thin-film SMD parts on the keyboard PCB underside.

For the standard TLC555 astable model:

\[
f = \frac{1.44}{(R_A1 + 2R_B)C}
\]

The 20-note table uses R_A1=10kΩ and C=10nF. Its corrected E96 resistor pairs have a nominal mathematical error below 0.7 cents. Timer thresholds, capacitor tolerance, parasitics, contact resistance and temperature still affect the real instrument. Calibrate and measure all notes on the prototype.

## 3. Audio input, drive and mix

VCO_SQUARE is AC-coupled through C_AUDIO_IN1=1µF to AUDIO_IN and biased to VREF by R_AUDIO_BIAS1=100kΩ. U2 (MCP6004) buffers and drives the signal. P4 controls drive feedback; D3/D4 are antiparallel 1N4148 clipping diodes between DRIVE_OUT and DRIVE_FB. R_DRIVE_GAIN1 sets the minimum gain/feedback path. U2 also buffers VREF and the final wet/dry mix.

## 4. LFO and swept phaser

U8 is a TLC555CP low-frequency oscillator. R_LFO_A1=10kΩ, R_LFO_B1=47kΩ and C_LFO1=10µF set its rate. R_LFO_SMOOTH1=1kΩ and C_LFO_SMOOTH1=100µF smooth the waveform. P2 (500kΩ) adjusts modulation depth; Q1 (2N3904) drives the red LED D1 through R_LED1=470Ω.

The LED illuminates five GL5528 LDRs in a light-tight assembly: four LDRs are inserted into the four all-pass RC input paths and one controls the BBD clock. Each MCP6004 all-pass stage uses R_AP*_IN=47kΩ, R_AP*_FB=47kΩ, R_AP*_RC=33kΩ and C_AP*=10nF. P3 blends the dry and four-stage wet signal. Verify actual sweep range and response time; GL5528 tolerances and light coupling vary substantially.

## 5. BBD delay / modulated clock

U4 is a Coolaudio V3102D two-phase clock generator; U5 is a Coolaudio V3207D 1024-stage BBD. U4 pins 2/4 drive U5 pins 2/6; U4 pin 8 provides U5 VGG. The V3207 operates from 4–10V and specifies a 10–200kHz clock range.

The clock timing network uses R_CLK1=100kΩ, P1=250kΩ, C_CLK1=68pF, LDR_BBD1 and R_LDR_LIMIT1=100kΩ. The LDR is bounded by the 100kΩ limit resistor; the shared LFO LED modulates it. The nominal total resistance is about 100–450kΩ. Scaling from the V3102 reference point (180kΩ/68pF, approximately 40kHz) gives about 16–72kHz nominal and roughly 14–73kHz with component tolerances, inside the V3207's 10–200kHz range. Confirm with an oscilloscope before accepting the delay control.

The input path uses C_BBD_IN1=10µF, R_BBD_IN_FILTER1=10kΩ and C_BBD_IN_FILTER1=4.7nF, with R_BBD_FB1=470kΩ returning part of the wet signal. R_BBD_BIAS1/2 form the 47kΩ/47kΩ BBD_IN midpoint divider and C_BBD_BIAS1=10µF bypasses that bias node to AGND. C_BBD_SUPPLY1=22µF X7R is placed across +5V_A/AGND beside U4/U5, in addition to the 100nF local IC decouplers. The two BBD outputs each feed the summing node through 5.6kΩ resistors and have 100kΩ shunts. C_BBD_WET1=15nF provides the reconstruction low-pass; C_BBD_COUPLE1=10µF AC-couples the wet output and R_WET_BIAS1=100kΩ biases it to VREF.

The V3207 provides approximately 2.56–51.2ms delay over its specified clock range: this is chorus/flanging/short slap territory, not long echo.

## 6. Headphone output

U6 is an LM386N-1 at gain 20 (pins 1 and 8 open). Pin 6 = +5V_A; pin 4 = AGND; pin 3 = MASTER_IN; pin 5 = AMP_OUT; pin 7 uses C_BYPASS1=10µF. C_HP_OUT1=220µF couples the output. R_ZOBEL1=10Ω in series with C_ZOBEL1=47nF provides the output stability network. Separate 10Ω resistors feed TRS tip and ring; sleeve is AGND. Test into 32Ω and 64Ω dummy loads for clipping, oscillation, DC offset, output level and turn-on/off transients before connecting headphones.

## 7. Controls and board link

- P1 DELAY: 250kΩ linear.
- P2 MOD DEPTH: 500kΩ linear.
- P3 PHASER MIX: 100kΩ linear.
- P4 DRIVE: 100kΩ linear.
- P5 MASTER: 100kΩ audio/log.
- P6 VCO CAL: 5kΩ 10-turn trimmer.
- J10 board link: +5V_A, AGND, AMP_OUT and KEY_DISCH on pins 1–4.
- J11–J13 are 1×2 mechanical support connector pairs. Female sockets are on the main board; male headers are on the underside of the keyboard board. E-tec BE1-004-S111-55 / BE1-002-S111-55 sockets plus Harwin M20-9990445 / M20-9990245 headers give a nominal 13.59mm board gap.

## 8. Release checks still required

The generated main and keyboard boards route and pass KiCad DRC with zero violations and zero unconnected pads. CI also checks that all J10–J13 pad coordinates match by pin number. Before ordering, confirm sample mating depth and retention for the selected E-tec S111 / Harwin M20 connector pairs, inspect a 3D stack against the 155×96×35mm enclosure, and verify rear keyboard resistors clear main-board components. Then bench-test pitch calibration, boost ripple/current, LFO/LDR response, BBD clock range, audio noise, headphone output and battery runtime. Do not treat DRC as proof of analog performance.
