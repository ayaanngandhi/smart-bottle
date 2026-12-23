#!/usr/bin/env python3
"""Generate the battery envelope STP and the fit-check assembly STP.

Requires: build123d (pip install build123d)

Inputs (official manufacturer STEP files, kept verbatim):
  ../stp/radxa_zero_3w.stp
  ../stp/waveshare_2.8inch_hdmi_lcd_h.stp

Outputs:
  ../stp/battery_105050_3000mah.stp
  ../stp/smart_bottle_cap_fit_check.stp
  ../fit_check_report.json

Fit-check conventions (all mm):
  - Display: front glass surface at Z=0, displaying toward -Z; recentered in XY.
  - Radxa ZERO 3W: 2 mm behind the display, connector edge on the same -Y side
    as the display HDMI/USB-C edge.
  - Battery: 2 mm behind the Radxa ZERO 3W, centered.
  - All parts must stay inside a 70 x 70 mm XY footprint.
"""
import json
from pathlib import Path

from build123d import Box, Compound, Location, export_step, fillet, import_step

HERE = Path(__file__).resolve().parent
STP = HERE.parent / "stp"
REPORT = HERE.parent / "fit_check_report.json"

WS_SRC = STP / "waveshare_2.8inch_hdmi_lcd_h.stp"
RX_SRC = STP / "radxa_zero_3w.stp"

# Battery envelope from generic 105050 datasheet tolerance stack:
# 50 +/-4 length, 50 +/-0.5 width, 10 +/-0.2 thickness -> worst case 54 x 50.5 x 10.2.
# Nominal Robu NOVA listing: 50 (L) x 48 (W) mm, 49 g, 100 mm leads + protection PCB.
batt = fillet(Box(54.0, 50.5, 10.2).edges(), 2.0)
batt.label = "battery_105050_3000mah_worstcase_envelope"
export_step(batt, str(STP / "battery_105050_3000mah.stp"))

# Official display STEP bbox: x[-33.3, 33.25], y[-29.2, 28.6], z[-5.3, 9.9]
# Shift XY to centre (33.3-33.25)/2=0.025, (29.2-28.6)/2=0.3; Z so front glass = 0.
disp = import_step(str(WS_SRC)).move(Location((0.025, 0.3, 5.3)))

# Official Radxa STEP bbox: x[0, 65.02], y[-1.5, 30.01], z[-4.48, 8.5].
# Centre X (-32.5), align connector overhang (local y=-1.5) with the display edge
# y=-28.9 (translate Y -27.4), Z min 17.2 (2 mm gap above display top 15.2).
radx = import_step(str(RX_SRC)).move(Location((-32.5, -27.4, 21.68)))

# Battery centred, 2 mm behind Radxa (Radxa top 30.18, battery min 32.18).
batt_asm = batt.move(Location((0.0, 0.0, 37.28)))
batt_asm.label = "battery_105050"

asm = Compound(children=[disp, radx, batt_asm])
asm.label = "smart_bottle_cap_fit_check"
export_step(asm, str(STP / "smart_bottle_cap_fit_check.stp"), write_pcurves=False)


def bbox(shape):
    b = shape.bounding_box()
    return {
        "min": [round(b.min.X, 2), round(b.min.Y, 2), round(b.min.Z, 2)],
        "max": [round(b.max.X, 2), round(b.max.Y, 2), round(b.max.Z, 2)],
        "size": [round(b.size.X, 2), round(b.size.Y, 2), round(b.size.Z, 2)],
    }


report = {
    "units": "mm",
    "parts": {
        "display": bbox(disp),
        "radxa_zero_3w": bbox(radx),
        "battery_105050": bbox(batt_asm),
    },
    "assembly": bbox(asm),
    "vertical_gaps_mm": {
        "display_to_radxa": round(bbox(radx)["min"][2] - bbox(disp)["max"][2], 2),
        "radxa_to_battery": round(bbox(batt_asm)["min"][2] - bbox(radx)["max"][2], 2),
    },
    "within_70x70_footprint": (
        bbox(asm)["size"][0] <= 70.0 and bbox(asm)["size"][1] <= 70.0
    ),
    "notes": [
        "Display model: official Waveshare 2.8inch HDMI LCD (H) STEP (3D Drawing).",
        "Radxa model: official Radxa ZERO 3W 3D STEP (includes GPIO header, z -4.48..8.5).",
        "Battery model is a dimensional envelope only, not a manufacturer drawing.",
        "Display + Radxa + battery stack height is 42.38 mm with 2 mm gaps; enclosure walls add more.",
    ],
}
REPORT.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
