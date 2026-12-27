# Parts selection — revised engineering baseline

| Function | Selected part | Package | Notes |
|---|---|---|---|
| Battery | 2×AA holder | Wire/panel | Alkaline or NiMH pair in series |
| Boost | Microchip MCP1640BT-I/CHY | SOT-23-6 | Discrete synchronous boost from 2×AA to 5.13V; 4.7µH inductor, 10µF input and 2×22µF output capacitors, 324kΩ/100kΩ feedback divider |
| Pitch oscillator | TI TLC555CP | PDIP-8 | CMOS 555, 2–15V, active part; use for key-selectable astable VCO |
| VCO timing capacitor | 10nF C0G/NP0, 1% or better | Through-hole preferred | Place directly beside U1 timing pins |
| Key resistors | E96 0.1% metal film | Axial | Two per key; see hardware/keyboard_values.csv |
| Audio op amp | Microchip MCP6004-I/P | DIP-14 | 1.8–6V, quad RRIO, 1MHz GBW; validate slew/bandwidth |
| BBD clock | Coolaudio V3102D | DIP-8 | Two-phase clock for V3207 family |
| BBD delay | Coolaudio V3207D | DIP-8 | 1024-stage, 4–10V, 2.56–51.2ms |
| Headphone amp | TI LM386N-1 | DIP-8 | 4–12V supply; mono; output network requires validation |
| Clip diodes | 1N4148 | DO-35 | Antiparallel with current limiting |
| Phaser | MCP6004 stages | DIP-14 | Four first-order all-pass stages, fixed network at initial prototype |
| Controls | P1/P2 500k linear; P3/P4 100k linear; P5 100k audio; P6 5k 10-turn trim | Panel mount / PCB trim | Delay, LFO modulation depth, phaser mix, drive, master and VCO calibration |

## Corrected keyboard oscillator

The old CD40106 RC calculation is superseded. TLC555CP pins 2 and 6 are tied together at KEY_TIMING; pin 7 is KEY_DISCH; 10nF timing capacitor goes from KEY_TIMING to AGND; R_A=10k from +5V_A to KEY_DISCH. The stylus is wired to KEY_TIMING. Each copper key connects to KEY_DISCH through its own two-resistor E96 network. See hardware/REFERENCE_CIRCUIT.md.

The resistor table uses the ideal TLC555 astable equation and two-resistor combinations to minimize nominal equal-temperament error. Use 0.1% parts. The assembled instrument still requires measured calibration; component tolerances and timer threshold variation are not represented in the simple equation.

## Boost module details

The Adafruit 4654 board exposes VIN, GND, 5V and EN pads and is adjusted to approximately 5.2V. Vendor measurements indicate max 5V output current around 500mA at 2.5V input and 800mA at 3.0V input. Those are module measurements, not a guarantee for all AA cells or duty cycles. Measure actual current, battery sag, ripple and runtime.

## Unfinished circuit sections

The V3207 reference circuit, BBD filters, clock modulation, swept-phaser LFO/control, exact LM386 headphone output network and complete KiCad pin allocation must still be captured and reviewed. No part substitution is allowed without checking package and pinout.
