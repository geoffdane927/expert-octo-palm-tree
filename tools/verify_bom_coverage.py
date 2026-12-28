#!/usr/bin/env python3
"""Ensure every schematic component is represented in the production BOM."""
from __future__ import annotations

import csv
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NON_ELECTRICAL = {"BAT-HOLDER", "PCB-MAIN", "PCB-KB"}
SPECIAL_RANGES = {
    "RKEY01A1-RKEY20B1": [
        f"RKEY{i:02d}{side}1" for i in range(1, 21) for side in ("A", "B")
    ],
    "LDR_BBD1-LDR_PH4": ["LDR_BBD1", *(f"LDR_PH{i}" for i in range(1, 5))],
    "C_AP11-C_AP41": [f"C_AP{i}1" for i in range(1, 5)],
    "R_HP_TIP1-R_HP_RING1": ["R_HP_TIP1", "R_HP_RING1"],
}


def expand_reference_field(field: str) -> list[str]:
    expanded: list[str] = []
    for token in (part.strip() for part in field.split(";")):
        if not token or token in NON_ELECTRICAL:
            continue
        if token in SPECIAL_RANGES:
            expanded.extend(SPECIAL_RANGES[token])
            continue
        if "-" not in token:
            expanded.append(token)
            continue
        left, right = token.split("-", 1)
        match_left = re.fullmatch(r"(.*?)(\d+)(.*)", left)
        match_right = re.fullmatch(r"(.*?)(\d+)(.*)", right)
        if not match_left or not match_right:
            raise AssertionError(f"Cannot expand BOM reference range: {token}")
        prefix, first, suffix = match_left.groups()
        prefix2, last, suffix2 = match_right.groups()
        if prefix != prefix2 or suffix != suffix2:
            raise AssertionError(f"Unsupported BOM reference range: {token}")
        start, end = int(first), int(last)
        if end < start:
            raise AssertionError(f"Descending BOM reference range: {token}")
        width = max(len(first), len(last))
        expanded.extend(f"{prefix}{n:0{width}d}{suffix}" for n in range(start, end + 1))
    return expanded


def main() -> None:
    netlist_path = Path(sys.argv[1])
    bom_path = Path(sys.argv[2])
    root = ET.parse(netlist_path).getroot()
    schematic_refs = {comp.attrib["ref"] for comp in root.findall("./components/comp")}

    with bom_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    bom_refs: list[str] = []
    for row in rows:
        bom_refs.extend(expand_reference_field(row["Ref"]))

    duplicates = sorted({ref for ref in bom_refs if bom_refs.count(ref) > 1})
    if duplicates:
        raise AssertionError(f"Duplicate references in BOM: {duplicates}")
    bom_set = set(bom_refs)
    missing = sorted(schematic_refs - bom_set)
    extra = sorted(bom_set - schematic_refs)
    if missing or extra:
        raise AssertionError(
            f"BOM coverage mismatch: {len(missing)} missing={missing}; "
            f"{len(extra)} extra={extra}"
        )
    print(f"BOM coverage verified: all {len(schematic_refs)} schematic components are listed exactly once.")


if __name__ == "__main__":
    main()
