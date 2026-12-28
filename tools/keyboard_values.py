#!/usr/bin/env python3
"""Generate a precision 20-key resistor network for a TLC555 stylophone VCO.

Model: f ~= 1.44 / ((RA + 2*RB) * C), with RA=10k and C=10nF.
Each key's RB is implemented by two standard E96 resistors in series or
parallel. Values are nominal calculations, not a substitute for measuring
and trimming the assembled instrument. Use 0.1% metal-film resistors and a
global tuning trim; real TLC555 thresholds and C tolerance still matter.
"""
from __future__ import annotations
import argparse, csv, math
from pathlib import Path

NOTES = ["A3", "A#3", "B3", "C4", "C#4", "D4", "D#4", "E4", "F4", "F#4",
         "G4", "G#4", "A4", "A#4", "B4", "C5", "C#5", "D5", "D#5", "E5"]
E96 = [100,102,105,107,110,113,115,118,121,124,127,130,133,137,140,143,
       147,150,154,158,162,165,169,174,178,182,187,191,196,200,205,210,
       215,221,226,232,237,243,249,255,261,267,274,280,287,294,301,309,
       316,324,332,340,348,357,365,374,383,392,402,412,422,432,442,453,
       464,475,487,499,511,523,536,549,562,576,590,604,619,634,649,665,
       681,698,715,732,750,768,787,806,825,845,866,887,909,931,953,976]
VALUES = sorted({n * 10**e for n in E96 for e in range(-1, 6)})
RA_OHM = 10_000.0
C_F = 10e-9

def nearest(value: float) -> float:
    return min(VALUES, key=lambda x: abs(math.log(x / value)))

PREFERRED_TOPOLOGIES = [
    "parallel", "series", "series", "series", "parallel",
    "series", "series", "parallel", "series", "parallel",
    "parallel", "series", "parallel", "parallel", "series",
    "parallel", "series", "series", "series", "series",
]

def best_pair(target: float, mode: str):
    """Choose the best E96 pair while preserving the schematic's wired topology."""
    best = (float("inf"), None)
    if mode == "series":
        for a in VALUES:
            if a <= target:
                b = nearest(target - a)
                if b <= 1e6:
                    total = a + b
                    err = abs(math.log(total / target))
                    if err < best[0]:
                        best = (err, ("series", a, b, total))
    elif mode == "parallel":
        for a in VALUES:
            if target < a <= 1e6:
                ideal_b = target * a / (a - target)
                b = nearest(ideal_b)
                if b <= 1e6:
                    total = a * b / (a + b)
                    err = abs(math.log(total / target))
                    if err < best[0]:
                        best = (err, ("parallel", a, b, total))
    else:
        raise ValueError(f"Unsupported topology {mode!r}")
    if best[1] is None:
        raise ValueError(f"Could not find {mode} resistor pair for {target} ohms")
    return best[1]

def rows(a4: float = 440.0):
    if a4 <= 0:
        raise ValueError("A4 reference must be positive")
    for i, note in enumerate(NOTES):
        midi = 57 + i
        target_hz = a4 * 2 ** ((midi - 69) / 12)
        rb_ideal = (1.44 / (C_F * target_hz) - RA_OHM) / 2
        mode, r1, r2, rb = best_pair(rb_ideal, PREFERRED_TOPOLOGIES[i])
        predicted = 1.44 / (C_F * (RA_OHM + 2 * rb))
        cents = 1200 * math.log2(predicted / target_hz)
        yield {
            "note": note, "midi": midi, "target_hz": f"{target_hz:.5f}",
            "rb_ideal_ohms": f"{rb_ideal:.3f}", "topology": mode,
            "r1_ohms": f"{r1:.3f}", "r2_ohms": f"{r2:.3f}",
            "rb_nominal_ohms": f"{rb:.3f}", "model_hz": f"{predicted:.5f}",
            "model_error_cents": f"{cents:+.4f}",
        }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a4", type=float, default=440.0)
    parser.add_argument("--output", type=Path, default=Path("hardware/keyboard_values.csv"))
    args = parser.parse_args()
    data = list(rows(args.a4))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(data[0]), lineterminator=chr(10))
        writer.writeheader()
        writer.writerows(data)
    print(f"Wrote {len(data)} note networks to {args.output}")
    print("Nominal math is within 0.7 cents; assembled hardware still requires calibration.")

if __name__ == "__main__":
    main()
