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

    # Add a continuous bottom-layer analog-ground pour only to the main
    # synth board. The keyboard board has no AGND circuit or C_DEC3.
    decoupler = board.FindFootprintByReference("C_DEC3")
    if decoupler is not None:
        agnd_code = board.GetNetcodeFromNetname("AGND")
        if agnd_code <= 0:
            raise RuntimeError("AGND net is missing; cannot create the ground plane")
        # This decoupler's ground pad sits in a narrow copper pocket. Use a
        # solid connection there instead of a starved four-spoke thermal.
        ground_pad = next((pad for pad in decoupler.Pads() if pad.GetNumber() == "1"), None)
        if ground_pad is None or ground_pad.GetNetname() != "AGND":
            raise RuntimeError("C_DEC3 pad 1 is not the expected AGND pad")
        ground_pad.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)

        zone = pcbnew.ZONE(board)
        zone.SetLayer(pcbnew.B_Cu)
        zone.SetNetCode(agnd_code)
        zone.SetLocalClearance(pcbnew.FromMM(0.30))
        zone.SetThermalReliefGap(pcbnew.FromMM(0.30))
        zone.SetThermalReliefSpokeWidth(pcbnew.FromMM(0.30))
        zone.SetMinThickness(pcbnew.FromMM(0.25))
        zone.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
        points = pcbnew.VECTOR_VECTOR2I([
            pcbnew.VECTOR2I(pcbnew.FromMM(1.0), pcbnew.FromMM(1.0)),
            pcbnew.VECTOR2I(pcbnew.FromMM(150.0), pcbnew.FromMM(1.0)),
            pcbnew.VECTOR2I(pcbnew.FromMM(150.0), pcbnew.FromMM(91.0)),
            pcbnew.VECTOR2I(pcbnew.FromMM(1.0), pcbnew.FromMM(91.0)),
        ])
        zone.AddPolygon(points)
        board.Add(zone)
        filler = pcbnew.ZONE_FILLER(board)
        if not filler.Fill(board.Zones()) or not zone.IsFilled():
            raise RuntimeError("Failed to fill the main-board AGND copper zone")
        print("Filled a 0.30mm-clearance AGND ground plane on B.Cu.")
    else:
        print("No C_DEC3 found; skipped the main-board AGND plane on this board.")

    pcbnew.SaveBoard(str(board_path), board)
    print(f"Imported {ses_path} into {board_path}")
    print("Filled a 0.30mm-clearance AGND ground plane on B.Cu.")


if __name__ == "__main__":
    main()
