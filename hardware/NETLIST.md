# Electrical connection reference — current KiCad schematic

The native schematic is `hardware/pocket_analog_synth.kicad_sch`. The exported design contains 172 schematic components and 96 named nets. KiCad ERC currently reports zero errors and zero warnings. The pin mappings below reflect the exported netlist.

## U1 — TLC555CP pitch oscillator

| Pin | Function | Net |
|---:|---|---|
| 1 | GND | AGND |
| 2 | TRIG | KEY_TIMING |
| 3 | OUT | VCO_SQUARE |
| 4 | RESET | +5V_A |
| 5 | CTRL | CTRL_CAP |
| 6 | THRES | KEY_TIMING |
| 7 | DISCH | KEY_DISCH |
| 8 | VDD | +5V_A |

C_TIMING1 = 10nF from KEY_TIMING to AGND; C_CTRL1 = 10nF from CTRL_CAP to AGND. R_A1 = 7.5kΩ from +5V_A to RA_TRIM. P6 is a 5kΩ trimmer: pin 1 = RA_TRIM and pins 2/3 = KEY_DISCH. Its midpoint gives about 10kΩ total R_A1. J2 pin 1 is KEY_TIMING and pin 2 is AGND. Each touch pad TP01–TP20 has its own KEY_PAD_n net and reaches KEY_DISCH through its individual two-resistor series/parallel network. All 40 RKEY resistors use 0805 0.1% thin-film SMD footprints on the keyboard PCB underside.

The inter-board interface is fully represented in the schematic: main-board socket J10 pin 4 and keyboard-board header J14 pin 4 both carry KEY_DISCH. The +5V_A, AGND and AMP_OUT pins are likewise paired on J10/J14.

## U2 — MCP6004 VREF / drive / mix

| Pin | Function | Net |
|---:|---|---|
| 1 | OUT A | OUT_BUFFER |
| 2 | IN A− | OUT_BUFFER |
| 3 | IN A+ | MIX_OUT |
| 4 | VDD | +5V_A |
| 5 | IN B+ | DRIVE_OUT |
| 6 | IN B− | DRY_MIX |
| 7 | OUT B | DRY_MIX |
| 8 | OUT C | DRIVE_OUT |
| 9 | IN C− | DRIVE_FB |
| 10 | IN C+ | AUDIO_IN |
| 11 | VSS | AGND |
| 12 | IN D+ | VREF_RAW |
| 13 | IN D− | VREF |
| 14 | OUT D | VREF |

## U3 — MCP6004 four-stage LDR-controlled phaser

| Channel | Output | Inverting input | Non-inverting input |
|---|---|---|---|
| A | PH4_OUT (pin 1) | PH4_INV (pin 2) | PH4_IN (pin 3) |
| B | PH3_OUT (pin 7) | PH3_INV (pin 6) | PH3_IN (pin 5) |
| C | PH2_OUT (pin 8) | PH2_INV (pin 9) | PH2_IN (pin 10) |
| D | PH1_OUT (pin 14) | PH1_INV (pin 13) | PH1_IN (pin 12) |

Each stage uses a 47kΩ input resistor, 47kΩ feedback resistor, 33kΩ RC resistor and 10nF capacitor. LDR_PH1–LDR_PH4 sit in the stage RC input paths and are illuminated by the shared LFO LED. P3 blends dry and wet signals.

## U4/U5 — BBD clock and delay

- U4 V3102D: 1 +5V_A, 2 BBD_CP1, 3 AGND, 4 BBD_CP2, 5 CLK_RC3, 6 CLK_RC2, 7 CLK_RC1, 8 BBD_VGG.
- U5 V3207D: 1 AGND, 2 BBD_CP1, 3 BBD_IN, 4 BBD_VGG, 5 +5V_A, 6 BBD_CP2, 7 BBD_OUT1, 8 BBD_OUT2.

The clock network uses R_CLK1=100kΩ, P1=250kΩ, C_CLK1=68pF, LDR_BBD1 and R_LDR_LIMIT1=100kΩ. LDR_BBD1 is bounded by the parallel 100kΩ limit resistor. Scaling from the V3102 reference point (180kΩ/68pF, approximately 40kHz) gives about 16–72kHz nominal and roughly 14–73kHz with tolerances, inside the V3207's 10–200kHz range. The actual clock range must still be measured.

The BBD input path includes C_BBD_IN1=10µF, R_BBD_IN_FILTER1=10kΩ, C_BBD_IN_FILTER1=4.7nF and R_BBD_FB1=470kΩ. R_BBD_BIAS1/2 form the 47kΩ/47kΩ BBD_IN midpoint divider; C_BBD_BIAS1=10µF bypasses that node to AGND. C_BBD_SUPPLY1=22µF X7R provides local +5V_A bulk decoupling beside U4/U5. The two outputs are mixed through 5.6kΩ resistors, shunted by 100kΩ resistors, and filtered by C_BBD_WET1=15nF before C_BBD_COUPLE1=10µF and R_WET_BIAS1=100kΩ bias the wet path to VREF.

## U6 — LM386N-1 headphone amplifier

Pin 1 NC, pin 2 AGND, pin 3 MASTER_IN, pin 4 AGND, pin 5 AMP_OUT, pin 6 +5V_A, pin 7 AMP_BYPASS, pin 8 NC. C_BYPASS1 is 10µF; C_HP_OUT1 is 220µF; R_ZOBEL1/C_ZOBEL1 are 10Ω/47nF; R_HP_TIP1/R_HP_RING1 are separate 10Ω series resistors.

## Battery input and reverse protection

- BT1 pin 1 = BAT_IN; pin 2 = AGND.
- D2 SS14 pin 2 (anode) = BAT_IN; pin 1 (cathode) = BAT_RAW.
- SW1 pin 1 = BAT_RAW; pin 2 = BAT_SW.

## U7 — MCP1640BT-I/CHY boost converter

| Pin | Function | Net |
|---:|---|---|
| 1 | SW | BOOST_SW |
| 2 | GND | AGND |
| 3 | EN | BAT_SW |
| 4 | FB | BOOST_FB |
| 5 | VOUT | +5V_RAW |
| 6 | VIN | BAT_SW |

L1=4.7µH from BAT_SW to BOOST_SW. C_BOOST_IN1=10µF from BAT_SW to AGND. C_BOOST_OUT1/2=22µF each from +5V_RAW to AGND. R_BOOST_TOP1=324kΩ and R_BOOST_BOTTOM1=100kΩ set approximately 5.13V. FB1 isolates +5V_RAW from +5V_A.

## U8 — TLC555CP LFO

| Pin | Function | Net |
|---:|---|---|
| 1 | GND | AGND |
| 2 | TRIG | LFO_TIMING |
| 3 | OUT | LFO_OUT |
| 4 | RESET | +5V_A |
| 5 | CTRL | LFO_CTRL |
| 6 | THRES | LFO_TIMING |
| 7 | DISCH | LFO_DISCH |
| 8 | VDD | +5V_A |

U8 generates the low-frequency modulation waveform. R_LFO_A1=10kΩ, R_LFO_B1=47kΩ and C_LFO1=10µF set the oscillator timing. R_LFO_SMOOTH1=1kΩ and C_LFO_SMOOTH1=100µF smooth the LED drive. P2 controls modulation depth; Q1 drives D1 through R_LED1=470Ω.

## Physical board link

- Main-board female sockets: J10 (1×4 active), J11/J12/J13 (1×2 mechanical supports).
- Keyboard-board underside male headers: J14 (1×4 active), J15/J16/J17 (1×2 mechanical supports).
- J10 and J14 share pin nets 1=+5V_A, 2=AGND, 3=AMP_OUT, 4=KEY_DISCH. The six mechanical-support connectors have explicit no-connect markers.
- The selected E-tec BE1 S161 sockets have DIM A=16.13mm and DIM B=2.30mm; Harwin M20 male headers list a 16.54mm mated stacking height. CI compares all mating pad coordinates by paired reference and pin number. Cross-brand fit still requires sample testing.

The KiCad-generated main and keyboard boards both pass DRC with zero violations and zero unconnected pads. The nominal assembly envelope is 42mm high including the 2×AA holder and a 3mm holder standoff. This verifies PCB connectivity and modeled geometry, not analog performance, cross-brand connector retention or physical enclosure fit.
