# Parts selection — engineering baseline

This locks down the intended families and practical sourcing choices. It is not a completed schematic BOM; values, footprints and quantities still need to be reconciled against a pin-verified circuit.

| Function | Selected part | Package / source | Design notes |
|---|---|---|---|
| AA boost | Adafruit MiniBoost 5V / TPS61023, PID 4654 | Assembled module, 4 pads | Input 2–5 V; output is specified as 5.2 V; pads are VIN, GND, 5V and EN. Use 2×AA only after confirming low-cell startup and loaded rail behaviour. |
| CMOS oscillator/LFO | CD40106BE | DIP-14 | Schmitt-trigger inverter; oscillator frequency must be calibrated on the real circuit. |
| Quad op amp | MCP6004-I/P | DIP-14 | 1.8–6.0 V supply, rail-to-rail I/O, 1 MHz typical GBW. Use 5.2 V rail only after checking all signal amplitudes and stability. |
| BBD clock | Coolaudio V3102D | DIP-8 | Pair with the V3207D family; do not assume compatibility with MN3007-series parts. |
| BBD delay | Coolaudio V3207D | DIP-8 | 1024 stages; 4–10 V supply; 2.56–51.2 ms delay range; clock range 10–200 kHz. |
| Headphone amplifier | LM386N-1 | DIP-8 | 4–12 V supply range for N-1. This is a mono power amp; output coupling, stability and safe headphone level need a measured design. |
| Clip diodes | 1N4148 | DO-35 | Antiparallel clipping pair, with current-limiting resistance. |
| Battery | 2×AA holder | Through-hole/wire leads | Alkaline or NiMH in series. Do not mix chemistries or old/new cells. |

## Power-module integration

The Adafruit MiniBoost 4654 uses the TPS61023 and has four labelled connections: VIN, GND, 5V and EN. The module product documentation describes 5.2 V output, not a precision 5.000 V rail. Its enable input is active high; the module's default pull-up enables it, and pulling EN low disables it. The existing PCB's 1×4 footprint is only a generic connector concept: the actual pad order, pitch and orientation must be checked against the exact module revision before the PCB footprint is frozen.

Two AA cells can provide a nominal 3.0 V alkaline or 2.4 V NiMH pack, but output current from the boost module is limited by input voltage, cell internal resistance and converter efficiency. Do not treat the module's headline 1 A rating as available from two AA cells. Establish the actual current budget and test at depleted-cell voltage.

## Op-amp and audio constraints

MCP6004 is a low-power general-purpose 1 MHz op amp. It may be adequate for low-frequency filters and control signals, but its 0.6 V/µs slew rate and limited GBW mean it must not be assumed suitable for every audio gain/filter stage. Allocate channels from a complete schematic and check gain-bandwidth, slew rate, output swing and capacitive loads. The design may need more than one DIP-14 package.

LM386N-1 has a 4 V minimum supply, so the selected 5.2 V module is nominally within its supply range. That alone does not prove safe or clean headphone performance. Calculate the output coupling capacitor and series isolation resistors for the intended headphone loads; verify with 32 Ω and 64 Ω dummy loads before listening.

## Required sourcing checks

Before purchasing a production batch, verify current manufacturer lifecycle, distributor stock, genuine Coolaudio BBD/clock devices, exact package suffixes and approved alternates. Online stock and prices change. Do not buy unverified vintage MN-series parts as substitutes.
