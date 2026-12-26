# KiCad PCB status

## Revised mechanical/electrical concept
- Target instrument envelope: approximately 155 × 96 × 35 mm.
- PCB outline concept: 151 × 92 mm, with case clearance to be verified.
- 20 exposed-copper key pads, A3 through E5, arranged as 12 white and 8 black notes.
- One 9V PP3 battery through a snap lead; no boost module.
- Through-hole LM386N-1 DIP-8 output amplifier for 3.5 mm headphones.

## Assembly approach
All soldered ICs are DIP through-hole; resistors are axial; capacitors radial; transistors TO-92; diodes DO-35; external pots/switch/battery connect through 2.54 mm headers. The key pads themselves are exposed PCB copper and do not need individual soldering. Prefer IC sockets for the DIP packages.

## Critical status
**Do not order this board.** The KiCad board remains a placement-only concept with no routed copper and no completed schematic. The new 20-key layout and LM386 footprint are placement guidance only. There has been no KiCad ERC/DRC or electrical validation. The power/bias scheme, BBD support network, pitch ladder, LM386 output coupling and headphone load all need schematic capture and bench testing before fabrication.

The larger 151 × 92 mm board may exceed the earlier bare-board cost estimate. Get a live PCBWay quote; under $30 is not guaranteed.