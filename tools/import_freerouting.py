#!/usr/bin/env python3
"""Import a FreeRouting Specctra session into a KiCad PCB."""
from __future__ import annotations

import sys
from pathlib import Path

import pcbnew


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: import_freerouting.py <board.kicad_pcb> <routes.ses>")
    board_path = Path(sys.argv[1])
    ses_path = Path(sys.argv[2])
    if not board_path.is_file():
        raise FileNotFoundError(board_path)
    if not ses_path.is_file():
        raise FileNotFoundError(ses_path)

    board = pcbnew.LoadBoard(str(board_path))
    if board is None:
        raise RuntimeError(f"Cannot load KiCad board: {board_path}")
    if not hasattr(pcbnew, "ImportSpecctraSES"):
        raise RuntimeError("This KiCad pcbnew build lacks ImportSpecctraSES")

    result = pcbnew.ImportSpecctraSES(board, str(ses_path))
    if result is False:
        raise RuntimeError(f"KiCad failed to import FreeRouting session: {ses_path}")

    pcbnew.SaveBoard(str(board_path), board)
    print(f"Imported {ses_path} into {board_path}")


if __name__ == "__main__":
    main()
