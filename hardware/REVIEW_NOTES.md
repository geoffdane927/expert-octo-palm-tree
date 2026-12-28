# Engineering review — current generated prototype

## Verified by the current CI workflow

- Native KiCad schematic exports a netlist containing 163 components and 95 nets.
- KiCad ERC: 0 errors, 0 warnings.
- Main PCB: 105 footprints, 774 routed track segments, 30 vias; DRC has 0 violations and 0 unconnected pads.
- Keyboard PCB: 64 footprints, 165 routed track segments, 20 vias; DRC has 0 violations and 0 unconnected pads.
- All four board-to-board connector pairs J10–J13 pass a pad-by-pad XY alignment check. J10 carries +5V_A, AGND, AMP_OUT and KEY_DISCH; J11–J13 are mechanical supports.
- CI exports Gerbers, PTH/NPTH drill files and the main-board assembly position CSV.
- The 20-key E96 resistor network is regenerated and tested for monotonic note order and less than 0.2 cents of ideal-model error.

## Remaining release blockers

1. **Connector stack:** verify samples of E-tec BE1-004-S111-55 / BE1-002-S111-55 sockets and Harwin M20-9990445 / M20-9990245 headers for insertion depth and retention. The female 11.05mm body plus 2.54mm male housing gives a nominal 13.59mm board gap.
2. **Battery packaging:** the Adafruit 4194 holder is 58.2×32×13.6mm. The 13.59mm board gap plus both 1.6mm PCBs and the holder totals 30.39mm before solder-tail clearance, insulation/standoffs, wiring and case walls. Verify the 35mm enclosure budget and do not let the holder contact exposed THT solder joints.\n2. **3D fit:** inspect the two-board assembly at the 13.59mm nominal gap with rear keyboard resistors, main-board components, battery holder, switch, five controls, stylus connector and headphone jack inside the 155×96×35mm enclosure.
3. **Analog prototype:** measure every note and calibrate P6; check VCO drift, stylus contact effects, boost ripple/current, alkaline/NiMH battery runtime, LFO/LDR response, BBD clock limits and delay sweep.
4. **Audio safety/quality:** measure output DC, clipping, oscillation, transients and output level into 32Ω and 64Ω dummy loads. Confirm no excessive headphone level.
5. **Grounding/noise:** the current routed main board has no copper zones; inspect return-current paths and test boost/BBD clock noise coupling into VREF and the VCO. Add a ground pour if measurements show it is needed.
6. **Supplier BOM:** confirm exact manufacturer part numbers and availability for all ICs, the inductor, capacitors, panel controls, battery holder, jack and board-link connectors.

## Release decision

**HOLD — routed prototype, not yet a production release.** The schematic and PCB connectivity checks pass, and fabrication layers have been generated. Do not order a production quantity until the connector/3D stack and analog bench checks above are complete.
