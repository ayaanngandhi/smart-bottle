# CAD — component STEP files and fit-check

All units are **millimetres**. These files are for Fusion 360 (File → Open/Import) and for checking the 70 × 70 mm footprint target.

## Files (`stp/`)

- `waveshare_2.8inch_hdmi_lcd_h.stp` — **official Waveshare 2.8inch HDMI LCD (H) 3D Drawing**, unmodified. Source: [Waveshare wiki → 3D Drawing](https://www.waveshare.com/wiki/2.8inch_HDMI_LCD_(H)) (file `2.8inch HDMI LCD (H0.stp` in the zip).
- `radxa_zero_3w.stp` — **official Radxa ZERO 3W 3D STEP**, unmodified (includes the populated 40-pin GPIO header). Source: [Radxa hardware download directory](https://dl.radxa.com/zero3/docs/hw/3w/) → `radxa_zero_3w_3d_stp.zip`.
- `battery_105050_3000mah.stp` — **dimensional envelope only**, modelled from the generic 105050 datasheet tolerance stack (10 ±0.2 × 50 ±0.5 × 50 ±4 mm → worst case 54 × 50.5 × 10.2 mm, 2 mm edge fillets). This is not a supplier drawing; the NOVA listing says ≈ 50 × 48 mm, 49 g, 100 mm leads + protection PCB. Leads are not modelled — reserve space for them.
- `smart_bottle_cap_fit_check.stp` — 3-part assembly (display + Radxa + battery) in the fit-check layout below. **Packaging check only — not an enclosure or print-ready design.**

`fit_check_report.json` holds the measured bounding boxes from the script run.

## Measured dimensions (from the official STEP files)

- **Waveshare display:** overall bbox **66.55 × 57.8 × 15.2 mm**. Glass/display window ≈ 57.9 × 43.6 mm, offset toward +X/−Y (margins ≈ 7.1 mm on the −X button edge, ≈ 10.3 mm on +Y). Four rear bosses Ø5.5 × 8.2 mm tall with Ø2.0 holes at ≈ (−29.9, +25.0), (−29.7, −24.0), (+28.3, −23.9), (+28.3, +25.0) → ≈ 58.1 × 48.9 mm pattern. Ports on the **−Y edge**: HDMI body X ≈ −8.5..5.5, Y ≈ −29.2..−18.2; USB-C Power&Touch X ≈ −25.1..−18.9, Y ≈ −28.7..−21.4; touch-selector switch X ≈ 17.7..19.2. Three backlight buttons on the **−X edge**.
- **Radxa ZERO 3W:** bbox **65.02 × 31.51 × 12.98 mm** with the GPIO header (z −4.48..+8.5). Headerless thickness ≈ **7.6 mm** (top components max z ≈ 3.16). Mounting holes Ø2.82 at (3.55, 3.60), (3.60, 26.45), (61.40, 3.60), (61.40, 26.50) mm → 57.85 × 22.85 mm pattern. Connectors all on the **Y = 0 long edge**: Micro HDMI X 9.2–15.7, USB-C 1 X 37.1–46.0, USB-C 2 X 49.6–58.5 (overhang 1.25–1.5 mm, height ≈ 3.0–3.2 mm). 40-pin header on the opposite long edge (Y 24.1–29.2, to z 8.5); microSD mouth on the X = 0 short edge (underside).

## Fit-check layout

- Display front glass face at Z = 0, screen facing −Z, centred in XY (bbox X ±33.27, Y ±28.9, Z 0..15.2).
- Radxa ZERO 3W 2 mm behind the display (Z 17.2..30.18); centred in X; connector edge aligned to the display's HDMI/USB-C (−Y) edge (radxa Y −28.9..+2.61).
- Battery envelope 2 mm behind the Radxa (Z 32.18..42.38), centred (X ±27, Y ±25.25).
- Assembly bbox **66.55 × 57.8 × 42.38 mm** → fits inside a 70 × 70 mm **footprint**, but **not** inside a 70 × 70 mm outer enclosure with 2 mm walls (inner 66 × 66 < 66.55).
- Minimum outer footprint for 2 mm walls + 0.5 mm clearance ≈ **72 × 63 mm**; suggested working envelope **≈ 74 × 64 × 48 mm**. Headerless Radxa drops stack height to ≈ 37.0 mm (≈ 42 mm enclosure height).
- 2 mm vertical gaps are minimum electrical/cable clearance. Wiring, battery isolation, plug overmolds and thermal spacing need more room; the final enclosure is not designed yet.

## Regenerate

```bash
pip install build123d   # optional; only needed to rebuild the battery + fit-check files
python cad/scripts/make_fit_check.py
```

## Attribution / licence

The two manufacturer STEP files are redistributed unmodified from their public download pages (links above) for interoperability/CAD reference; check the manufacturers' terms before commercial redistribution. Everything else in this directory is part of this repository (MIT).
