# Electrical connection reference — KiCad schematic draft

The native KiCad schematic is now at `hardware/pocket_analog_synth.kicad_sch`. It assigns every pin on U1–U7, battery, power switch, stylus and headphone connector to a named net. It also draws the full 20-note keyboard resistor network: 40 individual resistor symbols, with each note using the exact two-resistor series or parallel pair from `hardware/keyboard_values.csv`.

## Pin-level assignments

### U1 — TLC555CP VCO (PDIP-8)
| Pin | Signal | Net |
|---:|---|---|
| 1 | GND | AGND |
| 2 | TRIG | KEY_TIMING |
| 3 | OUT | VCO_SQUARE |
| 4 | RESET | +5V_A |
| 5 | CTRL | CTRL_CAP |
| 6 | THRES | KEY_TIMING |
| 7 | DISCH | KEY_DISCH |
| 8 | VDD | +5V_A |

C_TIMING = 10nF from KEY_TIMING to AGND; C_CTRL = 10nF from CTRL_CAP to AGND. R_A = 10k from +5V_A to KEY_DISCH. Stylus J2 pin 1 connects KEY_TIMING. The 20 physical touch pads each connect to KEY_DISCH through their individual resistor pair. J4 and J5 are the single-wire KEY_DISCH daughterboard/mainboard interconnects.

### U2 — MCP6004 VREF / drive / mix (DIP-14)
| Pin | Function | Net |
|---:|---|---|
| 1 | OUT A | VREF |
| 2 | IN A− | VREF |
| 3 | IN A+ | VREF_RAW |
| 4 | VDD | +5V_A |
| 5 | IN B+ | AUDIO_IN |
| 6 | IN B− | DRIVE_FB |
| 7 | OUT B | DRIVE_OUT |
| 8 | OUT C | DRY_MIX |
| 9 | IN C− | DRY_MIX |
| 10 | IN C+ | VCO_BUFFER |
| 11 | VSS | AGND |
| 12 | IN D+ | MIX_OUT |
| 13 | IN D− | OUT_BUFFER |
| 14 | OUT D | OUT_BUFFER |

### U3 — MCP6004 four-stage fixed phaser (DIP-14)
| Pin | Function | Net |
|---:|---|---|
| 1/2/3 | A out / − / + | PH1_OUT / PH1_INV / PH1_IN |
| 4 | VDD | +5V_A |
| 5/6/7 | B + / − / out | PH2_IN / PH2_INV / PH2_OUT |
| 8/9/10 | C out / − / + | PH3_OUT / PH3_INV / PH3_IN |
| 11 | VSS | AGND |
| 12/13/14 | D + / − / out | PH4_IN / PH4_INV / PH4_OUT |

### U4/U5 — BBD clock and delay
- U4 V3102D: 1 +5V_A, 2 BBD_CP1, 3 AGND, 4 BBD_CP2, 5 CLK_RC3, 6 CLK_RC2, 7 CLK_RC1, 8 BBD_VGG.
- U5 V3207D: 1 AGND, 2 BBD_CP1, 3 BBD_IN, 4 BBD_VGG, 5 +5V_A, 6 BBD_CP2, 7 BBD_OUT1, 8 BBD_OUT2.

### U6/U7 — headphone amplifier and boost module
- U6 LM386N-1: pin 1 NC, 2 AGND, 3 MASTER_IN, 4 AGND, 5 AMP_OUT, 6 +5V_A, 7 AMP_BYPASS, 8 NC. Pins 1 and 8 are marked no-connect in the schematic.
- U7 boost module: pin 1 BAT_SW, 2 AGND, 3 +5V_A, 4 BAT_SW (enable).

### Keyboard resistor network
Each key pad is its own `KEY_PAD_n` net. Each note's two E96 resistors are explicitly wired in the schematic as either series or parallel. The pad-to-probe timing arrangement remains: stylus = KEY_TIMING; selected key pad = KEY_DISCH through the resistor pair.

## What this schematic does not yet claim

This is a pin-connection and keyboard-network schematic, not a fully reviewed production schematic. It still needs the actual passive audio network drawn and checked: VREF decoupling, VCO/audio coupling, drive feedback and clipper, all four phaser RC networks, V3102 timing network and delay control, V3207 input/output filters and bias network, wet/dry mix, master pot, LM386 coupling/Zobel/headphone isolation, and local power decoupling. The schematic's logical JKEY symbol is not a physical connector; the 20 touch pads are PCB copper features to be placed on the new board.
