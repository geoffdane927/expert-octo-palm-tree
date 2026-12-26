#!/usr/bin/env python3
"""Validate every symbol in the local KiCad library independently."""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path


def balanced_end(source: str, start: int) -> int:
    depth = 0
    quoted = False
    escaped = False
    for index in range(start, len(source)):
        char = source[index]
        if quoted:
            if escaped:
                escaped = False
            elif char == "\\\\":
                escaped = True
            elif char == '"':
                quoted = False
            continue
        if char == '"':
            quoted = True
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return index + 1
    raise ValueError(f"Unbalanced S-expression beginning at byte {start}")


def extract_symbols(source: str):
    depth = 0
    quoted = False
    escaped = False
    symbols = []
    for index, char in enumerate(source):
        if quoted:
            if escaped:
                escaped = False
            elif char == "\\\\":
                escaped = True
            elif char == '"':
                quoted = False
            continue
        if char == '"':
            quoted = True
        elif char == "(":
            depth += 1
            if depth == 2 and source.startswith('(symbol "', index):
                match = re.match(r'\(symbol "([^"]+)"', source[index:])
                if not match:
                    raise ValueError(f"Cannot parse symbol name at byte {index}")
                end = balanced_end(source, index)
                symbols.append((match.group(1), source[index:end]))
        elif char == ")":
            depth -= 1
    return symbols


def main() -> int:
    library = Path(sys.argv[1]).resolve()
    source = library.read_text(encoding="utf-8")
    symbols = extract_symbols(source)
    first = source.find('(symbol "')
    if first < 0 or not symbols:
        raise SystemExit("No top-level symbols found")
    header = source[:first]
    failures = []
    with tempfile.TemporaryDirectory(prefix="kicad-symbol-check-") as tmp:
        root = Path(tmp)
        for name, block in symbols:
            symbol_file = root / f"{name}.kicad_sym"
            output = root / f"{name}-svg"
            output.mkdir()
            symbol_file.write_text(header + block + "\\n)\\n", encoding="utf-8")
            result = subprocess.run(
                ["kicad-cli", "sym", "export", "svg", "--output", str(output),
                 "--symbol", name, str(symbol_file)],
                text=True, capture_output=True,
            )
            if result.returncode:
                failures.append((name, (result.stderr or result.stdout).strip()))
    if failures:
        for name, error in failures:
            print(f"INVALID SYMBOL {name}: {error}")
        return 1
    print(f"Validated {len(symbols)} standalone KiCad symbols")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
