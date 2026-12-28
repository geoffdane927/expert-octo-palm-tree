# Engineering review — current generated prototype

## Verified by the current CI workflow

- Native KiCad schematic exports a netlist containing 163 components and 95 nets.
- KiCad ERC: 0 errors, 0 warnings.
- Main PCB: 108 footprints, 837 routed track segments, 34 vias and one filled B.Cu AGND zone; DRC has 0 violations, 0 unconnected pads and 0 footprint errors.
- Keyboard PCB: 64 footprints, 165 routed track segments and 20 vias; DRC has 0 violations, 0 unconnected pads and 0 footprint errors.
- main-board J10–J13 mate pad-for-pad with keyboard-board J14–J17. CI also verifies the J10 pin nets on both boards: +5V_A, AGND, AMP_OUT and KEY_DISCH.
- CI exports Gerbers, PTH/NPTH drill files and the main-board assembly position CSV.
- The 20-key A3–E5 E96 resistor network is regenerated and tested for monotonic note order; its worst nominal model error is 0.6817 cents.

## Remaining release blockers

1. **Connector stack:** verify samples of E-tec BE1-004-S161-55 / BE1-002-S161-55 sockets and Harwin M20-9990445 / M20-9990245 headers for insertion depth and retention. Harwin lists a 16.54mm mated stacking height for the M20 series; E-tec S161 accepts 0.64mm square pins. Cross-brand insertion depth and retention still require a physical sample check.
2. **Battery packaging:** the Adafruit 4194 holder is 58.2×32×13.6mm. The 16.54mm board gap plus both 1.6mm PCBs and the 13.6mm holder totals 33.34mm; adding a 3mm holder standoff gives 36.34mm and leaves 5.66mm in the 42mm case for insulation and walls. Verify the holder clears exposed THT solder joints.
3. **3D fit:** inspect the two-board assembly at the 16.54mm nominal gap with rear keyboard resistors, main-board components, battery holder, switch, five controls, stylus connector and headphone jack inside the 155×96×42mm enclosure.
4. **Analog prototype:** measure every note and calibrate P6; check VCO drift, stylus contact effects, boost ripple/current, alkaline/NiMH battery runtime, LFO/LDR response, BBD clock limits and delay sweep.
5. **Audio safety/quality:** measure output DC, clipping, oscillation, transients and output level into 32Ω and 64Ω dummy loads. Confirm no excessive headphone level.
6. **Grounding/noise:** the main board now has a single bottom-layer AGND pour. Measure boost/BBD clock noise coupling into VREF and the VCO; adjust the return-current layout only if bench measurements require it.
7. **Supplier BOM:** confirm exact manufacturer part numbers and availability for all ICs, the inductor, capacitors, panel controls, battery holder, jack and board-link connectors.

## Release decision

**HOLD — routed prototype, not yet a production release.** Schematic ERC, PCB DRC, connectivity, connector alignment and the 20-note resistor calculations pass CI. Do not order a production quantity until the connector samples, enclosure fit and analog bench tests above are complete.
