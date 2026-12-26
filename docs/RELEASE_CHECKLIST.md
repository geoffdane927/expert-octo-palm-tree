# Manufacturing release checklist

**Current status: HOLD — not released for fabrication or assembly.**

## Design files
- [x] Native KiCad schematic opens and exports an XML netlist/PDF in CI; the circuit itself is still incomplete.
- [ ] Every symbol pin, footprint, value and datasheet reference is verified.
- [x] TLC555 keyboard schematic contains 20 exposed pad symbols and 40 calculated resistor parts.
- [ ] Keyboard daughterboard generator maps the 20 pads, 40 resistors and KEY_DISCH output; validate generated PCB/netlist parity.
- [ ] PCB copper is fully routed; no unrouted items remain.
- [ ] Boost module pad order, battery polarity protection and current budget are verified.
- [ ] V3207/V3102 reference circuit and filters are reproduced correctly.
- [ ] LM386 output coupling, stability and headphone load calculations are reviewed.
- [ ] Review latest ERC report; resolve all unintended warnings. Keyboard PCB DRC must report zero violations.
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

The native schematic now opens and exports a netlist/PDF; it includes the 20 touch pads, 40 key resistors, VCO/VREF, BBD bias/mix, drive/master controls and headphone output passives. A two-layer keyboard daughterboard generator is in CI, but its PCB and DRC are not yet validated. The main audio/power PCB is still the old placement-only concept and must not be ordered. Phaser RC stages, V3102 timing control, chorus modulation, BBD filters, drive clipper and power protection remain incomplete. There are no Gerbers or measured prototype results. Do not submit any board for manufacture.
