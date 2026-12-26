#!/usr/bin/env python3
"""Generate first-pass CD40106 RC oscillator resistor values.

Calculation aid only. The 2.2*R*C approximation is not a calibrated circuit model.
Schmitt thresholds, loading, leakage, temperature and board parasitics change pitch.
"""
from __future__ import annotations
import argparse
import csv
import math
from pathlib import Path

NOTES = ["A3", "A#3", "B3", "C4", "C#4", "D4", "D#4", "E4", "F4", "F#4",
         "G4", "G#4", "A4", "A#4", "B4", "C5", "C#5", "D5", "D#5", "E5"]
# Approximate E192 preferred values generated from the standard logarithmic series.
E192 = sorted({round(100 * 10 ** (i / 192)) for i in range(192)})

def nearest_e192(value_ohms: float) -> float:
    candidates = [n * 10**e for e in range(-1, 7) for n in E192]
    return min(candidates, key=lambda x: abs(math.log(x / value_ohms)))

def rows(cap_nf: float, a4: float = 440.0):
    c = cap_nf * 1e-9
    for i, note in enumerate(NOTES):
        midi = 57 + i
        hz = a4 * 2 ** ((midi - 69) / 12)
        ideal = 1 / (2.2 * c * hz)
        selected = nearest_e192(ideal)
        predicted = 1 / (2.2 * c * selected)
        cents = 1200 * math.log2(predicted / hz)
        yield {"note": note, "midi": midi, "target_hz": f"{hz:.4f}",
               "ideal_ohms": f"{ideal:.1f}", "nearest_e192_ohms": f"{selected:.1f}",
               "model_hz": f"{predicted:.4f}", "model_error_cents": f"{cents:+.2f}"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cap-nf", type=float, default=10.0)
    p.add_argument("--a4", type=float, default=440.0)
    p.add_argument("--output", type=Path, default=Path("hardware/pitch_targets.csv"))
    a = p.parse_args()
    if a.cap_nf <= 0 or a.a4 <= 0:
        p.error("capacitance and A4 reference must be positive")
    data = list(rows(a.cap_nf, a.a4))
    a.output.parent.mkdir(parents=True, exist_ok=True)
    with a.output.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]))
        w.writeheader()
        w.writerows(data)
    print(f"Wrote {len(data)} first-pass values to {a.output}")
    print("These are NOT calibrated production values. Measure and trim every note.")

if __name__ == "__main__":
    main()
