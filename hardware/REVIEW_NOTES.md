# Independent design review — 2026-12-25

## Checks performed in this repository pass

- Replaced the old CD40106 2.2RC pitch estimate with a TLC555 astable model.
- Recomputed all 20 chromatic notes A3–E5 using f = 1.44 / ((RA + 2RB) C), RA=10kΩ and C=10nF.
- Selected two-resistor E96 series/parallel combinations for every key. An independent calculation reproduced the generated table and found worst-case ideal-model error of approximately 0.14 cents.
- Confirmed TLC555CP is a low-power CMOS 555 with a 2–15V operating range and PDIP-8 package.
- Confirmed V3102D and V3207D pin maps against the Coolaudio datasheets.
- Confirmed the Adafruit TPS61023 MiniBoost is a 2–5V input module with nominal 5.2V output; its published current limits depend on input voltage.
- Confirmed V3207 is a 1024-stage BBD with 4–10V supply and 10–200kHz clock range.
- Confirmed the LM386N-1 supply range includes the 5.2V rail.

## Critical unresolved issues

1. **No native KiCad schematic:** the repository contains a reference circuit document, not a schematic file with symbol pin-level connectivity.
2. **No routed PCB:** the existing board is an older placement concept and does not implement the TLC555 keyboard or complete effects circuitry.
3. **Effects not fully frozen:** chorus clock modulation and a swept phaser are still design tasks. The four-stage phaser described in the reference circuit is fixed, not swept.
4. **Audio circuit incomplete:** exact MCP6004 channel allocation, complete BBD filtering/mixing and final LM386 network need KiCad capture and review.
5. **Power protection incomplete:** reverse-polarity protection and a measured AA-cell current/runtime budget are not finalized.
6. **No KiCad CLI available in the authoring environment:** ERC/DRC, netlist export, Gerbers and drill outputs could not be generated or checked.
7. **No physical validation:** note tuning, boost ripple, BBD feedthrough, headphone stability, enclosure fit and playability require a real prototype.

## Release decision

**HOLD — not approved for PCB fabrication or product assembly.** The revised keyboard resistor calculations are verified mathematically, but this does not make the hardware production-ready.
