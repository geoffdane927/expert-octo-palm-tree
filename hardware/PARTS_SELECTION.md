# Parts selection — current schematic baseline

| Function | Selected part | Package | Notes |
|---|---|---|---|
| Battery | Adafruit 4194 2×AA open holder, series | External JST-PH pigtail; 58.2×32×13.6mm | Two AA cells; 6in cable. Board/holder stack including 3mm holder standoff is 36.34mm, leaving 5.66mm in the 42mm case for insulation, solder-tail clearance and walls; verify in 3D. |
| Reverse polarity | SS14 Schottky diode | SMA | 1A series protection between battery positive and SW1 |
| Boost | Microchip MCP1640BT-I/CHY | SOT-23-6 | Discrete synchronous boost; 4.7µH inductor, 10µF input, 2×22µF output, 324kΩ/100kΩ feedback divider; 5.13V nominal |
| Pitch oscillator | TI TLC555CP | PDIP-8 | CMOS 555, key-selectable astable VCO |
| LFO | TI TLC555CP | PDIP-8 | Low-frequency oscillator for shared LED/LDR modulation |
| Audio op amps | Microchip MCP6004-I/P ×2 | DIP-14 | VREF buffer, drive/mix and four all-pass stages |
| BBD clock | Coolaudio V3102D | DIP-8 | Two-phase clock generator |
| BBD delay | Coolaudio V3207D | DIP-8 | 1024-stage BBD; 10–200kHz clock range |
| Headphone amp | TI LM386N-1 | DIP-8 | Mono headphone driver; verify with 32Ω/64Ω dummy loads |
| BBD bias bypass | 10uF 16V SMD aluminum electrolytic | 4×5.4mm | Stabilizes the 47kΩ/47kΩ BBD input bias midpoint |
| BBD local supply | 22uF 10V X7R MLCC | 1206 | Bulk decoupling adjacent to V3102/V3207 |
| Drive clipper | 1N4148 ×2 | DO-35 | Antiparallel feedback clipping pair |
| Phaser / clock modulation | GL5528 LDR ×5 and red LED | 5mm through-hole | Four LDRs in the all-pass stages and one in the BBD clock network; all optically driven by one LED |
| Controls | P1 250k linear; P2 500k linear; P3/P4 100k linear; P5 100k audio; P6 5k 10-turn trim | Panel pots / PCB trim | Delay, LFO modulation depth, phaser mix, drive, master and VCO calibration |
| Board link | E-tec BE1-004-S161-55 and BE1-002-S161-55 elevated female headers; Harwin M20-9990445 and M20-9990245 male headers | 2.54mm THT | E-tec S161 + Harwin M20-999 series has a manufacturer-listed 16.54mm mated stacking height; 6.1mm mating pins; J10 electrical, J11–J13 mechanical supports. |

## Keyboard oscillator

U1 is a TLC555CP. Pins 2 and 6 are tied to KEY_TIMING; pin 7 is KEY_DISCH; C_TIMING1 is 10nF from KEY_TIMING to AGND. R_A1 is 7.5kΩ in series with P6, a 5kΩ calibration trimmer. P6 midpoint gives approximately 10kΩ total. The stylus is wired to KEY_TIMING. Each of the 20 copper pads connects to KEY_DISCH through its own two-resistor E96 network in `hardware/keyboard_values.csv`.

The resistor table uses the ideal TLC555 astable equation with a nominal 10kΩ R_A1 and 10nF timing capacitor. The corrected E96 resistor combinations have a nominal mathematical error below 0.7 cents, but this does not include timer threshold variation, capacitor tolerance, stylus capacitance, contact resistance or temperature. Calibrate the assembled instrument.

## Boost converter

The current schematic uses the MCP1640BT-I/CHY directly, not an Adafruit module. SOT-23-6 pins are SW, GND, EN, FB, VOUT and VIN on pins 1–6 respectively. The feedback divider sets about 5.13V. Keep the inductor and input/output capacitor loops short, and measure input current, battery sag, ripple and runtime with alkaline and NiMH cells.

## Validation still required

KiCad ERC/DRC and board-to-board pad alignment are automated in CI. They do not prove audio quality or mechanical fit. Verify connector stack height, rear keyboard resistor clearance, control/jack/battery access, note calibration, BBD clock range, LDR sweep, headphone stability/output level and battery runtime on a physical prototype.
