# Manufacturing release checklist

**Current status: HOLD — not released for fabrication or assembly.**

## Design files
- [ ] Native KiCad schematic opens without recovery warnings.
- [ ] Every symbol has verified pin numbers, values, footprints and datasheet references.
- [ ] Annotated schematic netlist matches PCB connectivity.
- [ ] PCB is fully routed with no unrouted items.
- [ ] Copper zones, return paths, decoupling and converter keep-out are reviewed.
- [ ] ERC and DRC reports are attached and reviewed; no errors remain.
- [ ] Test points exist for battery, boosted rail, VREF, oscillator, BBD clock and audio output.
- [ ] Gerbers, drill files, outline and fabrication notes are generated from the released KiCad revision.
- [ ] BOM contains manufacturer part numbers, quantities, packages, approved alternates and sourcing status.
- [ ] Assembly drawing and polarity map are present.

## Product validation
- [ ] All 20 notes meet ±10 cents after calibration.
- [ ] Power, ripple and runtime tests pass with alkaline and NiMH cells.
- [ ] Audio tests pass with 32 Ω and 64 Ω loads.
- [ ] Converter whine, BBD clock bleed, oscillation and startup pops are acceptable.
- [ ] Stylus contact and key-pad wear tests pass.
- [ ] Case, holder, controls and jack physically fit.
- [ ] Extended prototype play test is documented.

## Known blockers
The repository currently has a placement-concept PCB only. It has no completed schematic, verified netlist, routed copper, fabrication outputs or physical test results. Do not submit the existing PCB to a manufacturer as a finished design.
