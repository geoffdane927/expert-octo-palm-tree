# Pocket Analog Synth

A battery-powered, monophonic analogue stylus synthesizer inspired by the original 20-note Stylophone. Target enclosure: **155 × 96 × 35 mm**. Twenty chromatic copper touch pads span A3–E5 and are played with a wired conductive stylus.

## Current electrical direction

- Two replaceable AA cells (alkaline or NiMH), an SS14 series reverse-polarity diode and a discrete MCP1640BT-I/CHY synchronous boost converter (5.13V nominal).
- TLC555CP CMOS timer as the pitch oscillator. Each key selects a precision resistor pair; the probe is wired to the timing capacitor node.
- 3.5mm stereo headphone jack, mono duplicated to left/right.
- MCP6004 audio stages, Coolaudio V3102D/V3207D BBD delay core and LM386N-1 headphone amplifier.
- Five controls: DELAY (250kΩ), CHORUS, PHASER, DRIVE and MASTER.
- Through-hole parts wherever practical.

## Engineering files

- [Design brief](docs/DESIGN.md)
- [Native KiCad pin-to-net schematic draft](hardware/pocket_analog_synth.kicad_sch)
- [Electrical pin-to-net reference](hardware/NETLIST.md)
- [Reference circuit and pin connections](hardware/REFERENCE_CIRCUIT.md)
- [Parts selection](hardware/PARTS_SELECTION.md)
- [BOM](hardware/BOM.csv)
- [Calculated 20-key resistor network](hardware/keyboard_values.csv)
- [Resistor calculator](tools/keyboard_values.py)
- [Assembly guide](docs/ASSEMBLY.md)
- [Build sequence](docs/BUILD_SEQUENCE.md)
- [Prototype test plan](docs/TEST_PLAN.md)
- [Manufacturing release checklist](docs/RELEASE_CHECKLIST.md)
- [Independent design review and remaining blockers](hardware/REVIEW_NOTES.md)
- [PCB status](hardware/PCB_STATUS.md)
- [Main PCB structural audit](hardware/MAIN_PCB_AUDIT.md)
- [Keyboard daughterboard generator](tools/build_keyboard_pcb.py)
- [Keyboard daughterboard KiCad project](hardware/keyboard_frontend.kicad_pro)
- [Local exposed touch-pad and KEY_DISCH footprints](hardware/Synth.pretty/)
- [Generated main-board KiCad PCB](hardware/pocket_analog_synth.kicad_pcb)

## Status: NOT RELEASED FOR FABRICATION

The KiCad schematic now captures the component-level VCO, LFO, four-stage LDR phaser, V3102/V3207 delay path (including BBD bias and local bulk decoupling), drive/mix, LM386 output and discrete boost circuits. ERC reports zero errors or warnings. Both generated PCBs route and pass KiCad DRC with zero violations and zero unconnected pads; an automated check also confirms that main-board J10–J13 and keyboard-board J14–J17 mating pad coordinates match by pin number. The selected E-tec BE1 S161 / Harwin M20 connector pair is modeled against the Harwin-listed 16.54mm mated stacking height; cross-brand mating, 3D enclosure clearance and physical prototype testing remain release gates. The enclosure height target is now 42mm, including a 3mm nominal battery-holder standoff.

The resistor table is ideal math. Actual note accuracy depends on the TLC555, timing capacitor, parasitics, resistor tolerances, stylus contact and temperature. Measure and tune the physical prototype. The BBD clock range, LDR modulation depth, audio noise, headphone output and battery runtime also require bench validation.

**Do not order the current PCB.** This repository is an engineering prototype package, not a production release.
