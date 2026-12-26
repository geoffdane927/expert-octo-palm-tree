# Manufacturing release checklist

**Current status: HOLD — not released for fabrication or assembly.**

## Design files
- [ ] Complete native KiCad schematic exists and opens without recovery warnings.
- [ ] Every symbol pin, footprint, value and datasheet reference is verified.
- [ ] TLC555 key network contains 20 exposed pads and 40 calculated resistor parts.
- [ ] Schematic-generated netlist matches every PCB pad and net.
- [ ] PCB copper is fully routed; no unrouted items remain.
- [ ] Boost module pad order, battery polarity protection and current budget are verified.
- [ ] V3207/V3102 reference circuit and filters are reproduced correctly.
- [ ] LM386 output coupling, stability and headphone load calculations are reviewed.
- [ ] ERC and DRC reports are attached, reviewed and have zero errors.
- [ ] Gerbers, drill files, outline and fabrication notes are generated from the released revision.
- [ ] BOM has exact manufacturer part numbers, quantities, packages and approved alternates.
- [ ] Assembly drawing, polarity map and test-point map are present.

## Product validation
- [ ] All 20 notes measured within ±10 cents after calibration.
- [ ] Fresh/depleted alkaline and NiMH pairs pass power and runtime tests.
- [ ] Boost ripple and transients are acceptable under maximum load.
- [ ] No audible converter whine or BBD clock bleed.
- [ ] BBD clock stays inside its datasheet range at all control settings.
- [ ] Phaser/chorus/drive controls behave as intended and do not cause oscillation.
- [ ] Headphone output passes 32Ω and 64Ω dummy-load tests.
- [ ] Startup/shutdown pops and maximum listening level are acceptable.
- [ ] All keys are reachable and stylus contact is reliable.
- [ ] Enclosure, battery holder, pots, switch and jack physically fit.
- [ ] Extended prototype play test is documented.

## Known blockers

The repository currently contains an earlier placement-only PCB, not a routed board. The TLC555 reference circuit and resistor calculator are new design inputs, not a complete KiCad schematic. Effects circuits and power protection still need final schematic capture. There are no ERC/DRC reports, Gerbers or measured prototype results. Do not submit the existing board for manufacture.
